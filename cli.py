import json
from typing import Any

import requests  # type: ignore

from app.main import MessageRequest


chatbot_id = "dating_partner_chatbot_v1"
chatbot_state: dict[str, Any] = {}
messages: list[dict[str, str]] = []

while True:
    response = requests.post(
        url="http://127.0.0.1:8000/",
        json={
            "chatbot_id": chatbot_id,
            "chatbot_state": chatbot_state,
            "messages": messages,
        },
        headers={
            "X-API-KEY": "my-chatbot-service-api-key",
        },
    )

    if response.status_code != 200:
        print(f"Error {response.status_code}")
        print()

    response_json = response.json()

    reply_message = response_json["reply_message"]
    print(json.dumps(response_json, ensure_ascii=False, indent=2))
    print()

    chatbot_state = response_json["chatbot_state"]
    messages.append({
        "sender_role": reply_message["sender_role"],
        "content": reply_message["content"],
    })

    if response_json["is_blocked"] or response_json["is_completed"]:
        print(json.dumps(response_json["user_traits"], ensure_ascii=False, indent=2))
        print()
        break

    user_message_content = input("User message: ")
    print()

    messages.append({
        "sender_role": "user",
        "content": user_message_content,
    })
