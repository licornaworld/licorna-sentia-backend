from rest_framework import mixins, viewsets

from apps.assessments.models import ProfileAssessmentSnapshot
from apps.assessments.serializers import ProfileAssessmentSnapshotSerializer


class ProfileAssessmentSnapshotViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    serializer_class = ProfileAssessmentSnapshotSerializer

    def get_queryset(self):
        return ProfileAssessmentSnapshot.objects.filter(
            questionnaire_response__user=self.request.user
        ).select_related("questionnaire", "parent_profile", "child_profile")
