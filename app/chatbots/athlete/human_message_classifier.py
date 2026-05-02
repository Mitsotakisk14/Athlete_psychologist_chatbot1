from langchain.chat_models import init_chat_model
from langchain_core.messages import BaseMessage, SystemMessage

from app.chatbots.athlete.utils import deserialize_json
from app.chatbots.athlete.human_message_class_metadata import HumanMessageClassMetadata


class HumanMessageClassifier:
    def __init__(
            self,
            model_name: str,
            model_provider: str,
            api_key: str,
            human_message_classes_metadata: list[HumanMessageClassMetadata],
            ) -> None:
        self.model = init_chat_model(model_name, model_provider=model_provider, api_key=api_key)
        self.human_message_classes_metadata = human_message_classes_metadata

    def __call__(self, ui_messages: list[BaseMessage]) -> HumanMessageClassMetadata:
        system_message_content = "Classify the last user message:"
        for human_message_class_metadata in self.human_message_classes_metadata:
            system_message_content += f"\n- {human_message_class_metadata.name}: {human_message_class_metadata.description}"
        system_message_content += "\n\nRespond as JSON: {\"class_name\": str, \"justification\": str}"
        messages = (
            ui_messages +
            [SystemMessage(system_message_content)]
        )
        ai_message_content = self.model.invoke(messages).content
        assert isinstance(ai_message_content, str)
        ai_message = deserialize_json(ai_message_content)
        assert isinstance(ai_message, dict)
        human_message_class_name = ai_message["class_name"]
        assert isinstance(human_message_class_name, str)
        for human_message_class_metadata in self.human_message_classes_metadata:
            if human_message_class_name == human_message_class_metadata.name:
                return human_message_class_metadata
        raise RuntimeError("Unknown human message class name was predicted.")
