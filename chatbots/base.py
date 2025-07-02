from abc import ABC, abstractmethod
from typing import Any
from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True)
class ChatMessage:
    sender_role: str  # assistant, user
    content: str


@dataclass(frozen=True, kw_only=True)
class ChatbotResponseMessage:
    sender_role: str  # assistant, moderator
    content: str


@dataclass(frozen=True, kw_only=True)
class ChatbotProcessOutput:
    reply_message: ChatbotResponseMessage
    is_blocked: bool
    is_completed: bool
    user_traits: dict[str, Any] | None
    chatbot_state: dict[str, Any]


class Chatbot(ABC):
    @abstractmethod
    def process(self, chat_messages: list[ChatMessage], chatbot_state: dict[str, Any]) -> ChatbotProcessOutput:
        raise NotImplementedError
