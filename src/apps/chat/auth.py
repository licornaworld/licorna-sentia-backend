from __future__ import annotations

from urllib.parse import parse_qs

from django.contrib.auth.models import AnonymousUser
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken


class JWTAuthMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        query_string = scope.get("query_string", b"").decode()
        params = parse_qs(query_string)
        token = (params.get("token") or [None])[0]
        user = AnonymousUser()
        if token:
            auth = JWTAuthentication()
            try:
                validated = auth.get_validated_token(token)
                user = auth.get_user(validated)
            except InvalidToken:
                user = AnonymousUser()

        scope["user"] = user
        return await self.app(scope, receive, send)
