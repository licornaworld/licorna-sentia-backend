from __future__ import annotations

from rest_framework import serializers

from apps.chat.models import ChatMessage, ChatSession
from apps.profiles.models import ParentProfile


class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ("id", "session", "role", "content", "metadata", "created_at")


class ChatSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatSession
        fields = ("id", "parent_profile", "title", "is_active", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_parent_profile(self, value: ParentProfile):
        user = self.context["request"].user
        if value.user_id != user.id:
            raise serializers.ValidationError("Invalid parent profile")
        return value
