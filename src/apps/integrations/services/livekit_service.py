from __future__ import annotations

from django.conf import settings
from livekit import api


class LiveKitService:
    """Service that generates room-scoped LiveKit access tokens."""

    def generate_token(self, identity: str, room: str, name: str) -> dict:
        token = (
            api.AccessToken(settings.LIVEKIT_API_KEY, settings.LIVEKIT_API_SECRET)
            .with_identity(identity)
            .with_name(name)
            .with_grants(api.VideoGrants(room_join=True, room=room))
        )
        return {
            "token": token.to_jwt(),
            "ws_url": settings.LIVEKIT_WS_URL,
            "room": room,
            "identity": identity,
        }
