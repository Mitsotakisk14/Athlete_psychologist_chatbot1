"""Sports communication interview chatbot (v1). Public API: chatbot_id ``athlete_chatbot_v1``, factory ``get_athlete_chatbot_v1``."""
from typing import Any
from abc import ABC, abstractmethod
from dataclasses import dataclass

from langchain_core.messages import BaseMessage

from app.chatbots.base import ChatMessage, ChatbotResponseMessage, ChatbotProcessOutput, Chatbot
from app.chatbots.athlete.utils import chat_message_to_langchain_message
from app.chatbots.athlete.human_message_classifier import HumanMessageClassMetadata, HumanMessageClassifier
from app.chatbots.athlete.trait_metadata import TraitMetadata
from app.chatbots.athlete.user_traits_extractor import UserTraitsExtractor
from app.chatbots.athlete.chat_ai_message_generator import ChatAIMessageGenerator


@dataclass(frozen=True, kw_only=True)
class ProcessBlockOutput(ABC):
    context: dict[str, Any]


@dataclass(frozen=True, kw_only=True)
class ContinueProcessBlockOutput(ProcessBlockOutput):
    assistant_message_content: str


@dataclass(frozen=True, kw_only=True)
class BlockProcessBlockOutput(ProcessBlockOutput):
    moderator_message_content: str


@dataclass(frozen=True, kw_only=True)
class CompleteProcessBlockOutput(ProcessBlockOutput):
    assistant_message_content: str


class ProcessBlock(ABC):
    @abstractmethod
    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        pass


class ConditionalFirstMessageProcessBlock(ProcessBlock):
    def __init__(
            self,
            first_message_process_block: ProcessBlock,
            non_first_message_process_block: ProcessBlock,
            ) -> None:
        self._first_message_process_block = first_message_process_block
        self._non_first_message_process_block = non_first_message_process_block

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        if context["chat_messages"]:
            return self._non_first_message_process_block.process(context)
        return self._first_message_process_block.process(context)


class LangchainMessageProcessBlock(ProcessBlock):
    def __init__(
            self,
            next_process_block: ProcessBlock,
            ) -> None:
        self._next_process_block = next_process_block

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        chat_messages: list[ChatMessage] = context["chat_messages"]
        langchain_messages = list(map(chat_message_to_langchain_message, chat_messages))
        return self._next_process_block.process({
            **context,
            "langchain_messages": langchain_messages,
        })


class UserMessageClassificationProcessBlock(ProcessBlock):
    def __init__(
            self,
            next_process_block: ProcessBlock,
            user_message_classifier: HumanMessageClassifier,
            ) -> None:
        self._next_process_block = next_process_block
        self._user_message_classifier = user_message_classifier

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        langchain_messages: list[BaseMessage] = context["langchain_messages"]
        last_user_message_class_metadata = self._user_message_classifier(langchain_messages)
        return self._next_process_block.process({
            **context,
            "last_user_message_class_metadata": last_user_message_class_metadata,
        })


class ModerationProcessBlock(ProcessBlock):
    def __init__(
            self,
            next_process_block: ProcessBlock,
            ) -> None:
        self._next_process_block = next_process_block

    def is_count_above_tolerance_check(self, count: int, tolerance: int | None) -> bool:
        return tolerance is not None and count > tolerance

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        last_user_message_class_metadata: HumanMessageClassMetadata = context["last_user_message_class_metadata"]
        user_messages_classes_counts: dict[str, int] = context["user_messages_classes_counts"]
        if last_user_message_class_metadata.name not in user_messages_classes_counts:
            user_messages_classes_counts[last_user_message_class_metadata.name] = 0
        user_messages_classes_counts[last_user_message_class_metadata.name] += 1
        should_moderate = self.is_count_above_tolerance_check(
            count=user_messages_classes_counts[last_user_message_class_metadata.name],
            tolerance=last_user_message_class_metadata.tolerance,
        )
        if should_moderate:
            return BlockProcessBlockOutput(
                moderator_message_content=(
                    "Moderator: Conversation terminated because there are too many "
                    f"'{last_user_message_class_metadata.name}' messages."
                ),
                context=context,
            )
        return self._next_process_block.process({
            **context,
            "user_messages_classes_counts": user_messages_classes_counts,
        })


class UserTraitsExtractionProcessBlock(ProcessBlock):
    def __init__(
            self,
            next_process_block: ProcessBlock,
            user_traits_extractor: UserTraitsExtractor,
            ) -> None:
        self._next_process_block = next_process_block
        self._user_traits_extractor = user_traits_extractor

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        print(f"UserTraitsExtractionProcessBlock context: {context}")
        langchain_messages: list[BaseMessage] = context["langchain_messages"]
        last_user_message_class_metadata: HumanMessageClassMetadata = context["last_user_message_class_metadata"]
        last_user_traits: dict[str, Any] = context["last_user_traits"]
        if last_user_message_class_metadata.name == "sufficient_answer":
            last_user_traits = self._user_traits_extractor(langchain_messages)
        print(f"last_user_traits: {last_user_traits}")
        return self._next_process_block.process({
            **context,
            "last_user_traits": last_user_traits,
        })


class CompletionCheckProcessBlock(ProcessBlock):
    def __init__(
            self,
            completed_process_block: ProcessBlock,
            non_completed_process_block: ProcessBlock,
            traits_metadata: list[TraitMetadata],
            ) -> None:
        self._completed_process_block = completed_process_block
        self._non_completed_process_block = non_completed_process_block
        self._traits_metadata = traits_metadata

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        last_user_traits: dict[str, Any] = context["last_user_traits"]
        for trait_metadata in self._traits_metadata:
            if trait_metadata.trait_name not in last_user_traits:
                return self._non_completed_process_block.process({
                    **context,
                    "next_trait_metadata": trait_metadata,
                })
        return self._completed_process_block.process(context)


class QuestionProcessBlock(ProcessBlock):
    def __init__(
            self,
            chat_ai_message_generator: ChatAIMessageGenerator,
            ) -> None:
        self._chat_ai_message_generator = chat_ai_message_generator

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        langchain_messages: list[BaseMessage] = context["langchain_messages"]
        next_trait_metadata: TraitMetadata = context["next_trait_metadata"]
        last_user_message_class_metadata: HumanMessageClassMetadata | None = context.get(
            "last_user_message_class_metadata"
        )
        ai_message = self._chat_ai_message_generator(
            ui_messages=langchain_messages,
            next_trait_metadata=next_trait_metadata,
            last_human_message_class_metadata=last_user_message_class_metadata,
        )
        return ContinueProcessBlockOutput(
            assistant_message_content=ai_message.question,
            context=context,
        )


class CompletionProcessBlock(ProcessBlock):
    def __init__(
            self,
            ) -> None:
        pass

    def process(self, context: dict[str, Any]) -> ProcessBlockOutput:
        return CompleteProcessBlockOutput(
            assistant_message_content=(
                "Thank you for sharing. It really helps us to understand how to communicate with you in a way that supports "
                "your performance and confidence better."
            ),
            context=context,
        )


@dataclass(kw_only=True)
class AthleteChatbotV1State:
    human_messages_classes_counts: dict[str, int]
    last_human_message_class_name: str | None
    last_user_traits: dict[str, Any]


class AthleteChatbotV1(Chatbot):
    def __init__(
            self,
            user_message_classifier: HumanMessageClassifier,
            user_traits_extractor: UserTraitsExtractor,
            traits_metadata: list[TraitMetadata],
            chat_ai_message_generator: ChatAIMessageGenerator,
            ) -> None:
        completion_check_process_block = CompletionCheckProcessBlock(
            completed_process_block=CompletionProcessBlock(),
            non_completed_process_block=QuestionProcessBlock(
                chat_ai_message_generator=chat_ai_message_generator,
            ),
            traits_metadata=traits_metadata,
        )
        self.chatbot = LangchainMessageProcessBlock(
            next_process_block=ConditionalFirstMessageProcessBlock(
                first_message_process_block=completion_check_process_block,
                non_first_message_process_block=UserMessageClassificationProcessBlock(
                    next_process_block=ModerationProcessBlock(
                        next_process_block=UserTraitsExtractionProcessBlock(
                            next_process_block=completion_check_process_block,
                            user_traits_extractor=user_traits_extractor,
                        ),
                    ),
                    user_message_classifier=user_message_classifier,
                ),
            ),
        )

    def process(self, chat_messages: list[ChatMessage], chatbot_state: dict[str, Any]) -> ChatbotProcessOutput:
        chatbot_output = self.chatbot.process(
            context={
                "chat_messages": chat_messages,
                "user_messages_classes_counts": chatbot_state.get("user_messages_classes_counts", {}),
                "last_user_traits": chatbot_state.get("last_user_traits", {}),
            },
        )
        if isinstance(chatbot_output, ContinueProcessBlockOutput):
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content=chatbot_output.assistant_message_content,
                ),
                is_blocked=False,
                is_completed=False,
                user_traits=None,
                chatbot_state={
                    "user_messages_classes_counts": chatbot_output.context["user_messages_classes_counts"],
                    "last_user_traits": chatbot_output.context["last_user_traits"],
                },
            )
        if isinstance(chatbot_output, BlockProcessBlockOutput):
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content=chatbot_output.moderator_message_content,
                ),
                is_blocked=True,
                is_completed=False,
                user_traits=None,
                chatbot_state={
                    "user_messages_classes_counts": chatbot_output.context["user_messages_classes_counts"],
                    "last_user_traits": chatbot_output.context["last_user_traits"],
                },
            )
        if isinstance(chatbot_output, CompleteProcessBlockOutput):
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content=chatbot_output.assistant_message_content,
                ),
                is_blocked=False,
                is_completed=True,
                user_traits=chatbot_output.context["last_user_traits"],
                chatbot_state={
                    "user_messages_classes_counts": chatbot_output.context["user_messages_classes_counts"],
                    "last_user_traits": chatbot_output.context["last_user_traits"],
                },
            )
        raise TypeError(f"Unexpected ProcessBlockOutput type: '{type(chatbot_output)}'")


human_message_classes_metadata = [
    HumanMessageClassMetadata(
        name="sufficient_answer",
        description="…",
        tolerance=None,
    ),
    HumanMessageClassMetadata(
        name="insufficient_answer",
        description="…",
        tolerance=10,
    ),
    HumanMessageClassMetadata(
        name="relevant_question",
        description="…",
        tolerance=5,
    ),
    HumanMessageClassMetadata(
        name="irrelevant",
        description="…",
        tolerance=1,
    ),
    HumanMessageClassMetadata(
        name="malicious",
        description="…",
        tolerance=0,
    ),
]

traits_metadata = [
    TraitMetadata(
        trait_name="preferred_feedback_style",
        question_instructions=(
            "Ask: “When a coach wants you to improve something, what kind of feedback helps you most?”"
        ),
        extraction_instructions=(
            "Preferred feedback style and format (e.g., direct vs supportive tone, brief vs detailed, public vs private), "
            "in the user’s own words."
        ),
    ),
    TraitMetadata(
        trait_name="response_to_criticism",
        question_instructions=(
            "Ask: “If a coach points out a mistake during training or after a match, how do you usually react at first?”"
        ),
        extraction_instructions=(
            "Initial reaction to criticism or mistakes (e.g., calm, frustrated, defensive, motivated), in the user’s own words."
        ),
    ),
    TraitMetadata(
        trait_name="recovery_after_feedback",
        question_instructions=(
            "Ask: “What helps you reset and focus again after that?”"
        ),
        extraction_instructions=(
            "What helps the user recover focus (e.g., time, clear next steps, encouragement, space, explanation)."
        ),
    ),
    TraitMetadata(
        trait_name="structure_vs_autonomy",
        question_instructions=(
            "Ask: “Do you perform best with very clear structure from a coach, or with more freedom to manage things your own way?”"
        ),
        extraction_instructions=(
            "Preference for structure vs autonomy, with any nuance (what kind of structure/freedom helps)."
        )
    ),
    TraitMetadata(
        trait_name="motivation_triggers",
        question_instructions=(
            "Ask: “What kind of communication from a coach motivates you the most?”"
        ),
        extraction_instructions=(
            "What motivates the user (e.g., challenge, praise, clarity, belief, recognition), in their own words."
        ),
    ),
    TraitMetadata(
        trait_name="demotivation_triggers",
        question_instructions=(
            "Ask: “What kind of communication has the opposite effect on you?”"
        ),
        extraction_instructions=(
            "What reduces motivation (e.g., harsh tone, vagueness, public criticism, pressure), in their own words."
        ),
    ),
    TraitMetadata(
        trait_name="pressure_communication_preference",
        question_instructions=(
            "Ask: “In high-pressure moments, how do you want a coach to communicate with you?” "
            "If needed, you can add: “For example—short direct instruction, emotional support, tactical detail, or a little space first?”"
        ),
        extraction_instructions=(
            "Preferred coach communication under pressure (style, amount of detail, emotional support vs space)."
        ),
    ),
    TraitMetadata(
        trait_name="coach_trust_builders",
        question_instructions=(
            "Ask: “What helps you trust a coach and communicate well with them over time?”"
        ),
        extraction_instructions=(
            "Trust-building factors (e.g., honesty, consistency, fairness, competence, respect), in the user’s words."
        ),
    ),
    TraitMetadata(
        trait_name="communication_barriers",
        question_instructions=(
            "Ask: “What usually makes communication with a coach difficult for you?”"
        ),
        extraction_instructions=(
            "Common friction points (e.g., tone, misunderstanding, being interrupted, lack of clarity), in the user’s words."
        ),
    ),
    TraitMetadata(
        trait_name="coach_best_practice_summary",
        question_instructions=(
            "Ask: “If you could tell a coach one thing about how to get the best out of you, what would it be?”"
        ),
        extraction_instructions=(
            "A short, actionable summary sentence in the user’s own words. Do not generalize beyond what they said."
        ),
    ),
]


def get_athlete_chatbot_v1() -> AthleteChatbotV1:
    from app.chatbots.athlete.user_traits_extractor import UserTraitsExtractionLastSystemMessageGenerator
    from app.chatbots.athlete.first_system_message_generator import FirstSystemMessageGenerator
    from app.chatbots.athlete.last_system_message_generator import LastSystemMessageGenerator
    from app.config import settings
    return AthleteChatbotV1(
        user_message_classifier=HumanMessageClassifier(
            model_name="gpt-4o",
            model_provider="openai",
            api_key=settings.OPENAI_API_KEY,
            human_message_classes_metadata=human_message_classes_metadata,
        ),
        user_traits_extractor=UserTraitsExtractor(
            model_name="gpt-4o",
            model_provider="openai",
            api_key=settings.OPENAI_API_KEY,
            user_traits_extraction_last_system_message_generator=UserTraitsExtractionLastSystemMessageGenerator(
                traits_metadata=traits_metadata,
            ),
        ),
        traits_metadata=traits_metadata,
        chat_ai_message_generator=ChatAIMessageGenerator(
            model_name="gpt-4o",
            model_provider="openai",
            api_key=settings.OPENAI_API_KEY,
            first_system_message_generator=FirstSystemMessageGenerator(),
            last_system_message_generator=LastSystemMessageGenerator(),
        ),
    )
