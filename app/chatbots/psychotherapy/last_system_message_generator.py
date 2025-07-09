from app.chatbots.psychotherapy.trait_metadata import TraitMetadata
from app.chatbots.psychotherapy.human_message_class_metadata import HumanMessageClassMetadata


class LastSystemMessageGenerator:
    def __call__(
            self,
            next_trait_metadata: TraitMetadata | None,
            do_human_messages_exist: bool,
            last_human_message_class_metadata: HumanMessageClassMetadata | None,
            ) -> str:
        message = "Provide a new message following the JSON schema."
        if not do_human_messages_exist:
            message += "\nThank the patient for reaching out."
        else:
            assert last_human_message_class_metadata is not None
            last_human_message_class_name = last_human_message_class_metadata.name
            if last_human_message_class_name == "sufficient_answer":
                message += "\nIf relevant, you can write a sentence to show gratitude to what the user has shared or validate their feelings."
            elif last_human_message_class_name == "insufficient_answer":
                message += "\nThe last patient's answer was insufficient. Respond by asking for more information."
            elif last_human_message_class_name == "relevant_question":
                pass
            elif last_human_message_class_name in ["irrelevant", "malicious"]:
                message += "\nThe last patient's answer was irrelevant. Ask for a response in a strict manner while offering more guidance."
            else:
                raise RuntimeError
        message += "\nIf relevant, you can add a short, warm/empathetic intro before each question, to make the user feel more comfortable with sharing information."
        message += "\nThe related_field should be {next_trait_name}.".replace(
            "{next_trait_name}",
            "null" if next_trait_metadata is None else f"'{next_trait_metadata.trait_name}'"
        )
        if next_trait_metadata is not None:
            message += f"\nQuestion instructions: {next_trait_metadata.question_instructions}"
        return message
