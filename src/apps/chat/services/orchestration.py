from __future__ import annotations

from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer

from apps.chat.models import ChatMessage, ChatRole, ChatSession
from apps.chat.providers.base import AIProvider
from apps.chat.providers.mock import MockAIProvider


class ChatOrchestrationService:
    def __init__(self, ai_provider: AIProvider | None = None) -> None:
        self.ai_provider = ai_provider or MockAIProvider()

    def handle_user_message(self, session: ChatSession, content: str) -> tuple[ChatMessage, ChatMessage]:
        user_message = ChatMessage.objects.create(session=session, role=ChatRole.USER, content=content)
        ai_response = self.ai_provider.generate_response(content, session.parent_profile)
        assistant_message = ChatMessage.objects.create(
            session=session,
            role=ChatRole.ASSISTANT,
            content=ai_response.content,
            metadata=ai_response.metadata,
        )

        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f"chat_session_{session.id}",
            {
                "type": "chat.message",
                "message": {
                    "id": assistant_message.id,
                    "session_id": session.id,
                    "role": assistant_message.role,
                    "content": assistant_message.content,
                    "metadata": assistant_message.metadata,
                    "created_at": assistant_message.created_at.isoformat(),
                },
            },
        )
        return user_message, assistant_message
