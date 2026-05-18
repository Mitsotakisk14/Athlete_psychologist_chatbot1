from typing import Any

from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, SystemMessage

from app.chatbots.athlete.utils import deserialize_json
from app.chatbots.athlete.trait_metadata import TraitMetadata


class UserTraitsExtractionLastSystemMessageGenerator:
    def __init__(self, traits_metadata: list[TraitMetadata]) -> None:
        self.traits_metadata = traits_metadata

    def __call__(self):
        message = """Output a JSON based on the user’s conversation with this chatbot about coach–athlete scenarios so far.

Follow this schema (not including fields when information is missing):
{
    "leadership_and_visibility_preference": str,
    "conflict_and_trust_style": str,
    "preparation_and_responsibility_style": str,
    "emotional_response_to_pressure": str,
    "openness_to_new_coaching_methods": str,
    "tactical_reflection_and_learning_style": str
}"""
        message += "\n\nExtraction instructions:"
        for trait_metadata in self.traits_metadata:
            message += f"\n- {trait_metadata.trait_name}: {trait_metadata.extraction_instructions}"
        message += (
            "\nDo not invent data—omit any field if you lack sufficient information."
            "\nDo not include big_five_personality or any Big Five scores."
            "\nDo not diagnose."
        )
        return message


class UserTraitsExtractor:
    def __init__(
            self,
            model_name: str,
            model_provider: str,
            api_key: str,
            user_traits_extraction_last_system_message_generator: UserTraitsExtractionLastSystemMessageGenerator,
            ) -> None:
        self.model = init_chat_model(model_name, model_provider=model_provider, api_key=api_key)
        self.user_traits_extraction_last_system_message_generator = user_traits_extraction_last_system_message_generator

    def __call__(self, ui_messages: list[BaseMessage]) -> dict[str, Any]:
        if not ui_messages:
            return {}
        messages = (
            ui_messages +
            [SystemMessage(self.user_traits_extraction_last_system_message_generator())]
        )
        user_traits_content = self.model.invoke(messages).content
        assert isinstance(user_traits_content, str)
        user_traits = deserialize_json(user_traits_content)
        assert isinstance(user_traits, dict)
        return user_traits
