from dataclasses import dataclass

from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, SystemMessage


from app.chatbots.psychotherapy.utils import deserialize_json
from app.chatbots.psychotherapy.trait_metadata import TraitMetadata
from app.chatbots.psychotherapy.human_message_class_metadata import HumanMessageClassMetadata
from app.chatbots.psychotherapy.first_system_message_generator import FirstSystemMessageGenerator
from app.chatbots.psychotherapy.last_system_message_generator import LastSystemMessageGenerator


@dataclass(frozen=True, kw_only=True)
class AIMessage:
    related_field: str | None
    question: str
    is_conversation_completed: bool


class ChatAIMessageGenerator:
    def __init__(
            self,
            model_name: str,
            model_provider: str,
            api_key: str,
            first_system_message_generator: FirstSystemMessageGenerator,
            last_system_message_generator: LastSystemMessageGenerator,
            ) -> None:
        self.model = init_chat_model(model_name, model_provider=model_provider, api_key=api_key)
        self.first_system_message_generator = first_system_message_generator
        self.last_system_message_generator = last_system_message_generator

    def __call__(
            self,
            ui_messages: list[BaseMessage],
            next_trait_metadata: TraitMetadata | None,
            last_human_message_class_metadata: HumanMessageClassMetadata | None,
            ) -> AIMessage:
        messages = (
            [SystemMessage(self.first_system_message_generator())] +
            ui_messages +
            [SystemMessage(self.last_system_message_generator(next_trait_metadata, bool(ui_messages), last_human_message_class_metadata))]
        )
        ai_message_content = self.model.invoke(messages).content
        assert isinstance(ai_message_content, str)
        ai_message = deserialize_json(ai_message_content)
        assert isinstance(ai_message, dict)
        return AIMessage(
            related_field=ai_message["related_field"],
            question=ai_message["question"],
            is_conversation_completed=ai_message["is_conversation_completed"],
        )
