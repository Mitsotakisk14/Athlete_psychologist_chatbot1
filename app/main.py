from typing import Any
import secrets

from pydantic import BaseModel
from fastapi import FastAPI, status, Depends, HTTPException
from fastapi.security import APIKeyHeader

from app.chatbots.base import ChatMessage, Chatbot
from app.chatbots.dummy import DummyChatbot
from app.chatbots.athlete.chatbot import get_athlete_chatbot_v1
from app.config import settings
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    debug=settings.DEBUG,
    title=settings.PROJECT_NAME,
)

api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://id-preview--4bc527bb-de71-4581-a331-a5b173c10f5f.lovable.app",
        "https://4bc527bb-de71-4581-a331-a5b173c10f5f.lovableproject.com",
        "https://athlete-chat-profile.lovable.app",
    ],
    allow_credentials=False,
    allow_methods=["POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-API-KEY"],
)


def verify_key(key_to_test: str, real_key: str | None) -> bool:
    return (real_key is not None and secrets.compare_digest(key_to_test, real_key))


def verify_api_key(api_key: str = Depends(api_key_header)) -> None:
    if not verify_key(api_key, settings.API_KEY_1) and not verify_key(api_key, settings.API_KEY_2):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key",
        )


_athlete_chatbot_v1 = get_athlete_chatbot_v1()

chatbots: dict[str, Chatbot] = {
    "dummy_v1": DummyChatbot(
        expected_num_good_user_messages=3,
        max_num_bad_user_messages=2,
    ),
    "athlete_chatbot_v1": _athlete_chatbot_v1,
    # Deprecated alias (same instance); remove once all clients use athlete_chatbot_v1.
    "dating_partner_chatbot_v1": _athlete_chatbot_v1,
}


class MessageRequest(BaseModel):
    sender_role: str
    content: str


class ComputeChatbotReplyRequest(BaseModel):
    chatbot_id: str
    chatbot_state: dict[str, Any]
    messages: list[MessageRequest]


class ChatbotReplyMessageResponse(BaseModel):
    sender_role: str  # assistant, moderator
    content: str


class ChatbotReplyResponse(BaseModel):
    reply_message: ChatbotReplyMessageResponse
    is_blocked: bool
    is_completed: bool
    user_traits: dict[str, Any] | None
    chatbot_state: dict[str, Any]


@app.post(
    "/",
    response_model=ChatbotReplyResponse,
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(verify_api_key)],
    )
def compute_chatbot_reply(
        compute_chatbot_reply_request: ComputeChatbotReplyRequest,
        ):
    chatbot_id = compute_chatbot_reply_request.chatbot_id
    chatbot = chatbots.get(chatbot_id)
    if chatbot is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Chatbot not found.")
    chat_messages = [
        ChatMessage(
            content=message_request.content,
            sender_role=message_request.sender_role,
        )
        for message_request in compute_chatbot_reply_request.messages
    ]
    return chatbot.process(chat_messages, compute_chatbot_reply_request.chatbot_state)
