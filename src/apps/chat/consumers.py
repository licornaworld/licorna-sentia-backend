from __future__ import annotations

import json

from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer
from django.contrib.auth.models import AnonymousUser

from apps.chat.models import ChatSession
from apps.chat.services.orchestration import ChatOrchestrationService


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        user = self.scope.get("user")
        if not user or isinstance(user, AnonymousUser) or not user.is_authenticated:
            await self.close(code=4001)
            return

        self.session_id = int(self.scope["url_route"]["kwargs"]["session_id"])
        session_exists = await ChatSession.objects.filter(id=self.session_id, user=user).aexists()
        if not session_exists:
            await self.close(code=4004)
            return

        self.group_name = f"chat_session_{self.session_id}"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "group_name"):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        if not text_data:
            return
        payload = json.loads(text_data)
        message = payload.get("message", "").strip()
        if not message:
            return

        session = await ChatSession.objects.select_related("parent_profile").aget(id=self.session_id)
        service = ChatOrchestrationService()
        _, assistant_message = await sync_to_async(service.handle_user_message)(session, message)
        await self.send(text_data=json.dumps({"type": "assistant_ack", "message_id": assistant_message.id}))

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event["message"]))
