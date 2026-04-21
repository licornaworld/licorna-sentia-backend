from rest_framework import viewsets

from apps.profiles.models import ChildProfile, ParentProfile
from apps.profiles.serializers import ChildProfileSerializer, ParentProfileSerializer


class OwnerModelViewSet(viewsets.ModelViewSet):
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ParentProfileViewSet(OwnerModelViewSet):
    serializer_class = ParentProfileSerializer

    def get_queryset(self):
        return ParentProfile.objects.filter(user=self.request.user).order_by("-created_at")


class ChildProfileViewSet(OwnerModelViewSet):
    serializer_class = ChildProfileSerializer

    def get_queryset(self):
        return ChildProfile.objects.filter(user=self.request.user).order_by("-created_at")
