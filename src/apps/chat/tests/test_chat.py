import pytest
from apps.chat.models import ChatMessage, ChatRole, ChatSession
from apps.chat.services.orchestration import ChatOrchestrationService
from apps.profiles.models import ParentProfile
from apps.users.models import User
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_chat_session_and_message_persistence():
    user = User.objects.create_user(email="chat@example.com", password="StrongPass123!")
    parent = ParentProfile.objects.create(user=user, display_name="Parent")

    client = APIClient()
    client.force_authenticate(user=user)
    session_resp = client.post("/api/chat-sessions/", {"parent_profile": parent.id, "title": "Help"}, format="json")
    assert session_resp.status_code == 201

    session = ChatSession.objects.get(id=session_resp.data["id"])
    service = ChatOrchestrationService()
    user_msg, assistant_msg = service.handle_user_message(session, "How to handle tantrum?")

    assert user_msg.role == ChatRole.USER
    assert assistant_msg.role == ChatRole.ASSISTANT
    assert ChatMessage.objects.filter(session=session).count() == 2


@pytest.mark.asyncio
@pytest.mark.django_db(transaction=True)
async def test_websocket_connect_rejects_unauthorized():
    from channels.testing import WebsocketCommunicator
    from config.asgi import application

    communicator = WebsocketCommunicator(application, "/ws/chat/sessions/1/")
    connected, _ = await communicator.connect()
    assert connected is False
    await communicator.disconnect()
