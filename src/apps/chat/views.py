from rest_framework import decorators, generics, permissions, viewsets
from rest_framework.response import Response

from apps.chat.models import ChatSession
from apps.chat.serializers import ChatMessageSerializer, ChatSessionSerializer
from apps.integrations.serializers import LiveKitTokenSerializer
from apps.integrations.services.livekit_service import LiveKitService


class ChatSessionViewSet(viewsets.ModelViewSet):
    serializer_class = ChatSessionSerializer

    def get_queryset(self):
        return ChatSession.objects.filter(user=self.request.user).select_related("parent_profile")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @decorators.action(detail=True, methods=["get"])
    def messages(self, request, pk=None):
        session = self.get_queryset().get(pk=pk)
        messages = session.messages.order_by("created_at")
        return Response(ChatMessageSerializer(messages, many=True).data)


class LiveKitTokenView(generics.GenericAPIView):
    serializer_class = LiveKitTokenSerializer
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token_data = LiveKitService().generate_token(
            identity=f"user-{request.user.id}",
            room=serializer.validated_data["room_name"],
            name=request.user.email,
        )
        return Response(token_data)
