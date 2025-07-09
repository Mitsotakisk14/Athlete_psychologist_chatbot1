from typing import Any

from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, SystemMessage

from app.chatbots.psychotherapy.utils import deserialize_json
from app.chatbots.psychotherapy.trait_metadata import TraitMetadata


class UserTraitsExtractionLastSystemMessageGenerator:
    def __init__(self, traits_metadata: list[TraitMetadata]) -> None:
        self.traits_metadata = traits_metadata

    def __call__(self):
        message = """Output a JSON based on the information that the user has provided so far.
Follow this schema:
{
    "patient_concern": str,  # e.g. "work related stress" / "loss of family member"
    "patient_concern_extra_details": str,  # e.g. "the patient is criticized by their boss because they struggle to meet project deadlines"
    "goal_of_therapy": str,  # e.g. "develop effective communication strategies"
    "therapist_preferred_gender": str,  # e.g. "female", "no preference"
    "therapist_preferred_age_range": str,  # e.g. "25-30", "around 40", "no preference"
    "communication_style": str,  # one of: "passive", "aggressive", "passive-aggressive", "assertive", "avoidant/withholding", "overly talkative", "emotionally flooded", "intellectualizing"
}"""
        message += "\n\nExtraction instructions:"
        for trait_metadata in self.traits_metadata:
            message += f"\n- {trait_metadata.trait_name}: {trait_metadata.extraction_instructions}"
        message += "Do not include fields that cannot be filled with certainty based on the information provided by the user so far or for which saficient information has not been gathered yet."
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
