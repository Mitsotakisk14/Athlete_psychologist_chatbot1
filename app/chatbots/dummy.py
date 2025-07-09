from typing import Any

from app.chatbots.base import ChatMessage, ChatbotResponseMessage, ChatbotProcessOutput, Chatbot


class DummyChatbot(Chatbot):
    def __init__(self, expected_num_good_user_messages: int, max_num_bad_user_messages: int) -> None:
        self._expected_num_good_user_messages = expected_num_good_user_messages
        self._max_num_bad_user_messages = max_num_bad_user_messages

    def process(self, chat_messages: list[ChatMessage], chatbot_state: dict[str, Any]) -> ChatbotProcessOutput:
        if not chat_messages:
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content="Hi! Tell me something about you!",
                ),
                is_blocked=False,
                is_completed=False,
                user_traits=None,
                chatbot_state={
                    "good_user_messages_cnt": 0,
                    "bad_user_messages_cnt": 0,
                },
            )
        user_message_content = chat_messages[-1].content
        good_user_messages_cnt = int(chatbot_state["good_user_messages_cnt"])
        bad_user_messages_cnt = int(chatbot_state["bad_user_messages_cnt"])

        if "bad" in user_message_content:
            bad_user_messages_cnt += 1
            if bad_user_messages_cnt >= self._max_num_bad_user_messages:
                return ChatbotProcessOutput(
                    reply_message=ChatbotResponseMessage(
                        sender_role="moderator",
                        content="That's enough!",
                    ),
                    is_blocked=True,
                    is_completed=False,
                    user_traits=None,
                    chatbot_state={
                        "good_user_messages_cnt": good_user_messages_cnt,
                        "bad_user_messages_cnt": bad_user_messages_cnt,
                    },
                )
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content="That was bad...",
                ),
                is_blocked=False,
                is_completed=False,
                user_traits=None,
                chatbot_state={
                    "good_user_messages_cnt": good_user_messages_cnt,
                    "bad_user_messages_cnt": bad_user_messages_cnt,
                },
            )
        good_user_messages_cnt += 1
        if good_user_messages_cnt >= self._expected_num_good_user_messages:
            return ChatbotProcessOutput(
                reply_message=ChatbotResponseMessage(
                    sender_role="assistant",
                    content="Thank you for all the information!",
                ),
                is_blocked=False,
                is_completed=True,
                user_traits={
                    "last_user_message_content": user_message_content,
                },
                chatbot_state={
                    "good_user_messages_cnt": good_user_messages_cnt,
                    "bad_user_messages_cnt": bad_user_messages_cnt,
                },
            )
        return ChatbotProcessOutput(
            reply_message=ChatbotResponseMessage(
                sender_role="assistant",
                content=f"You said: '{user_message_content}'. Interesting!",
            ),
            is_blocked=False,
            is_completed=False,
            user_traits=None,
            chatbot_state={
                "good_user_messages_cnt": good_user_messages_cnt,
                "bad_user_messages_cnt": bad_user_messages_cnt,
            },
        )
