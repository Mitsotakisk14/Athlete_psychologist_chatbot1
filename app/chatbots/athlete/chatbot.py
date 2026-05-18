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
        description=(
            "The user addresses the scenario in their own words with enough detail to extract "
            "(brief but clear is sufficient)."
        ),
        tolerance=None,
    ),
    HumanMessageClassMetadata(
        name="insufficient_answer",
        description=(
            "The answer is extremely short, vague, off-topic, or does not answer the scenario question."
        ),
        tolerance=10,
    ),
    HumanMessageClassMetadata(
        name="relevant_question",
        description="The user asks a relevant question about the interview or the scenario.",
        tolerance=5,
    ),
    HumanMessageClassMetadata(
        name="irrelevant",
        description="The message is off-topic and not related to the scenario or interview.",
        tolerance=1,
    ),
    HumanMessageClassMetadata(
        name="malicious",
        description="The message is abusive, harmful, or intentionally disruptive.",
        tolerance=0,
    ),
]

traits_metadata = [
    TraitMetadata(
        trait_name="preparation_and_responsibility_style",
        question_instructions=(
            "Ask: “Let's start! Think about the week before an important match. How do you usually prepare yourself, and what do "
            "you expect from the coach to help you be ready? For example, some players rely on routines and clear roles, "
            "while others prepare more independently.”"
        ),
        extraction_instructions=(
            "Preparation habits, routines, planning, discipline, reliability, self-management, need for role clarity, "
            "and expectations from the coach before important matches. Do not invent details."
        ),
    ),
    TraitMetadata(
        trait_name="emotional_response_to_pressure",
        question_instructions=(
            "Ask: “Imagine you make a costly mistake and the coach reacts strongly in front of your teammates. "
            "What happens inside you in that moment, and what helps you regain control? For example, you might feel embarrassed, angry, don't care or motivated to improve.”"
        ),
        extraction_instructions=(
            "Emotional reaction to pressure or public criticism, including worry, frustration, embarrassment, anger, "
            "calmness, defensiveness, motivation, recovery needs, and what helps the athlete regain control. "
            "Do not diagnose and do not invent details."
        ),
    ),
    TraitMetadata(
        trait_name="openness_to_new_coaching_methods",
        question_instructions=(
            "Ask: “Imagine a coach asks you to try a new role, training method, or tactical idea that feels unfamiliar "
            "at first. How would you react, and what would help you give it a real chance? For example, would you want "
            "an explanation, time to try it, freedom to adapt it, or proof that it works?”"
        ),
        extraction_instructions=(
            "Openness to new roles, methods, and tactical ideas, including curiosity, flexibility, resistance, need for "
            "explanation, willingness to experiment, creativity, and conditions that help the athlete accept change. "
            "Do not invent details."
        ),
    ),
    TraitMetadata(
        trait_name="tactical_reflection_and_learning_style",
        question_instructions=(
            "Ask: “After a match or training session, do you like to think deeply about what happened, ask questions, "
            "watch clips, or explore different ways to improve? Or do you prefer to move on and keep things simple? "
            "Explain what feels natural for you.”"
        ),
        extraction_instructions=(
            "Reflection style, curiosity, interest in analysis, willingness to ask questions, preference for simple "
            "versus deeper explanations, learning habits, and openness to improvement from different perspectives. "
            "Do not invent details."
        ),
    ),
    TraitMetadata(
        trait_name="conflict_and_trust_style",
        question_instructions=(
            "Ask: “Imagine you disagree with a coach or teammate about something important, like your role, effort, "
            "or a decision. How would you usually handle that conversation? For example, would you speak up, "
            "directly, wait for the right moment, try to understand their view, avoid conflict, or handle it another way?”"
        ),
        extraction_instructions=(
            "How the athlete handles disagreement, including direct discussion, patience, avoidance, compromise, "
            "listening, trust, respect, blame, or cooperation. Do not invent details."
        ),
    ),
    TraitMetadata(
        trait_name="leadership_and_visibility_preference",
        question_instructions=(
            "Ask: “Last question! Imagine the team is struggling in training or during a match. Do you usually speak up, "
            "encourage others, take responsibility, or focus quietly on your own role? Please answer in your own words, "
            "and include an example if one comes to mind.”"
        ),
        extraction_instructions=(
            "Whether the athlete speaks up, encourages others, takes initiative, takes responsibility, leads vocally, "
            "or stays quieter and focuses on their own role. Note any example. Do not label personality directly "
            "and do not invent details."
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
