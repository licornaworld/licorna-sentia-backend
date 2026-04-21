from rest_framework import serializers


class LiveKitTokenSerializer(serializers.Serializer):
    room_name = serializers.CharField(max_length=255)
