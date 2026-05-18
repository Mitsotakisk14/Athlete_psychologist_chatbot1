from app.chatbots.athlete.trait_metadata import TraitMetadata
from app.chatbots.athlete.human_message_class_metadata import HumanMessageClassMetadata


class LastSystemMessageGenerator:
    # FIXME: Maybe mimic more the provided class definition
    def __call__(
            self,
            next_trait_metadata: TraitMetadata | None,
            do_human_messages_exist: bool,
            last_human_message_class_metadata: HumanMessageClassMetadata | None,
            ) -> str:
        message = (
            "Do not repeat questions already asked. "
            "Ask only about the next field.\n"
            "Provide a new message following the JSON schema."
        )
        if not do_human_messages_exist:
            message += "\nBegin with a friendly greeting."
        else:
            assert last_human_message_class_metadata is not None
            last_human_message_class_name = last_human_message_class_metadata.name
            if last_human_message_class_name == "sufficient_answer":
                message += (
                    "\nAcknowledge what they shared positively. "
                    "Do not ask a follow-up—proceed to the next scenario question."
                )
            elif last_human_message_class_name == "insufficient_answer":
                message += (
                    "\nThe last answer was extremely short, vague, or did not answer the question—"
                    "ask one gentle clarifying follow-up for the same field only. Do not advance to the next field."
                )
            elif last_human_message_class_name == "relevant_question":
                pass
            elif last_human_message_class_name in ["irrelevant", "malicious"]:
                message += "\nSteer back to the topic in a friendly way."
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
