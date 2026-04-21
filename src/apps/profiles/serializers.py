from rest_framework import serializers

from apps.profiles.models import ChildProfile, ParentProfile


class ParentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentProfile
        fields = "__all__"
        read_only_fields = ("id", "user", "created_at", "updated_at")


class ChildProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChildProfile
        fields = "__all__"
        read_only_fields = ("id", "user", "created_at", "updated_at")
