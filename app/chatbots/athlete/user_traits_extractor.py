from typing import Any

from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, SystemMessage

from app.chatbots.athlete.utils import deserialize_json
from app.chatbots.athlete.trait_metadata import TraitMetadata


class UserTraitsExtractionLastSystemMessageGenerator:
    def __init__(self, traits_metadata: list[TraitMetadata]) -> None:
        self.traits_metadata = traits_metadata

    def __call__(self):
        message = """Output a JSON based on the user’s conversation with this chatbot about coach–athlete communication so far.

Follow this schema (not including fields when information is missing):
{
    "preferred_feedback_style": str,
    "response_to_criticism": str,
    "recovery_after_feedback": str,
    "structure_vs_autonomy": str,
    "motivation_triggers": str,
    "demotivation_triggers": str,
    "pressure_communication_preference": str,
    "coach_trust_builders": str,
    "communication_barriers": str,
    "coach_best_practice_summary": str
}"""
        message += "\n\nExtraction instructions:"
        for trait_metadata in self.traits_metadata:
            message += f"\n- {trait_metadata.trait_name}: {trait_metadata.extraction_instructions}"
        message += (
            "\nDo not invent data—omit any field if you lack sufficient information."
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
