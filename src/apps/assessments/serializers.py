from rest_framework import serializers

from apps.assessments.models import ProfileAssessmentSnapshot


class ProfileAssessmentSnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileAssessmentSnapshot
        fields = "__all__"
        read_only_fields = (
            "id",
            "questionnaire_response",
            "questionnaire",
            "parent_profile",
            "child_profile",
            "target",
            "engine_version",
            "scores",
            "explanations",
            "created_at",
            "updated_at",
        )
