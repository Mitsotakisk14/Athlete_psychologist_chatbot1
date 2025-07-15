import json
from typing import Any

from langchain_core.messages import BaseMessage, AIMessage, HumanMessage

from app.chatbots.base import ChatMessage


def deserialize_json(serialized_json: str) -> Any:
    potential_prefix = "```json"
    potential_suffix = "```"
    if serialized_json.startswith(potential_prefix) and serialized_json.endswith(potential_suffix):
        serialized_json = serialized_json[len(potential_prefix):-len(potential_suffix)]
    return json.loads(serialized_json)


def chat_message_to_langchain_message(chat_message: ChatMessage) -> BaseMessage:
    if chat_message.sender_role == "assistant":
        return AIMessage(chat_message.content)
    if chat_message.sender_role == "user":
        return HumanMessage(chat_message.content)
    raise ValueError
