from typing import Any
from abc import ABC, abstractmethod
from dataclasses import dataclass

from langchain_core.messages import BaseMessage

from app.chatbots.base import ChatMessage, ChatbotResponseMessage, ChatbotProcessOutput, Chatbot
from app.chatbots.dating.utils import chat_message_to_langchain_message
from app.chatbots.dating.human_message_classifier import HumanMessageClassMetadata, HumanMessageClassifier
from app.chatbots.dating.trait_metadata import TraitMetadata
from app.chatbots.dating.user_traits_extractor import UserTraitsExtractor
from app.chatbots.dating.chat_ai_message_generator import ChatAIMessageGenerator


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
            assistant_message_content="Thank you so much for sharing—it really helps me find better matches for you! 😊",
            context=context,
        )


@dataclass(kw_only=True)
class DatingPartnerChatbotV1State:
    human_messages_classes_counts: dict[str, int]
    last_human_message_class_name: str | None
    last_user_traits: dict[str, Any]


class DatingPartnerChatbotV1(Chatbot):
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
        trait_name="dating_intent",
        question_instructions=(
            "Ask: “What kind of connection are you looking for—"
            "something casual, or a more serious long-term relationship?”"
        ),
        extraction_instructions="User’s stated intent: 'casual' or 'long_term'."
    ),
    TraitMetadata(
        trait_name="preferred_traits",
        question_instructions=(
            "Ask: “What qualities or values do you really appreciate in a partner? "
            "Feel free to mention age or lifestyle habits too.”"
        ),
        extraction_instructions=(
            "List of partner preferences: gender, age_range, lifestyle, values."
        )
    ),
    TraitMetadata(
        trait_name="personal_boundaries",
        question_instructions=(
            "Ask: “Do you have any personal boundaries—pace of communication or topics "
            "you’d rather avoid at first?”"
        ),
        extraction_instructions="Any comfort rules or limits the user shares."
    ),
    TraitMetadata(
        trait_name="relationship_goals",
        question_instructions=(
            "Ask: “Imagine your ideal relationship—what do you hope to share "
            "or achieve together?”"
        ),
        extraction_instructions="User’s relationship aspirations."
    ),
    TraitMetadata(
        trait_name="communication_style",
        question_instructions=(
            "Ask: “How do you like to communicate when you really like someone—"
            "lots of messages, playful banter, heartfelt texts?”"
        ),
        extraction_instructions=(
            "Description of user’s preferred communication approach."
        )
    ),  TraitMetadata(
        trait_name="additional_info",
        question_instructions=(
            "Ask: “Is there anything else you’d like me to know about you or your preferences?”"
        ),
        extraction_instructions="Any extra details the user volunteered beyond the previous questions."
    ),
    
    # big_five_personality is inferred later, not asked directly
]

def get_dating_partner_chatbot_v1() -> DatingPartnerChatbotV1:
    from app.chatbots.dating.user_traits_extractor import UserTraitsExtractionLastSystemMessageGenerator
    from app.chatbots.dating.first_system_message_generator import FirstSystemMessageGenerator
    from app.chatbots.dating.last_system_message_generator import LastSystemMessageGenerator
    from app.config import settings
    return DatingPartnerChatbotV1(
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
