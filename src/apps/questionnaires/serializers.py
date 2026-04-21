from __future__ import annotations

from rest_framework import serializers

from apps.assessments.services.scoring import AssessmentScoringService
from apps.profiles.models import ChildProfile, ParentProfile
from apps.questionnaires.models import (
    Question,
    QuestionAnswer,
    Questionnaire,
    QuestionnaireResponse,
    QuestionnaireTarget,
)


class QuestionChoiceSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    value = serializers.CharField()
    label = serializers.CharField()
    weight = serializers.FloatField()


class QuestionSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    code = serializers.CharField()
    text = serializers.CharField()
    question_type = serializers.CharField()
    is_required = serializers.BooleanField()
    metadata = serializers.JSONField()
    choices = QuestionChoiceSerializer(many=True)


class QuestionnaireSerializer(serializers.ModelSerializer):
    sections = serializers.SerializerMethodField()

    class Meta:
        model = Questionnaire
        fields = ("id", "code", "title", "description", "target", "version", "sections")

    def get_sections(self, obj):
        return [
            {
                "id": section.id,
                "title": section.title,
                "order": section.order,
                "questions": [
                    {
                        "id": q.id,
                        "code": q.code,
                        "text": q.text,
                        "question_type": q.question_type,
                        "is_required": q.is_required,
                        "metadata": q.metadata,
                        "choices": [
                            {"id": c.id, "value": c.value, "label": c.label, "weight": c.weight}
                            for c in q.choices.all()
                        ],
                    }
                    for q in section.questions.all()
                ],
            }
            for section in obj.sections.all()
        ]


class AnswerInputSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    value_text = serializers.CharField(required=False, allow_blank=True)
    value_number = serializers.FloatField(required=False)
    value_bool = serializers.BooleanField(required=False)
    value_single_choice_id = serializers.IntegerField(required=False)
    value_multi_choice_ids = serializers.ListField(child=serializers.IntegerField(), required=False)


class QuestionnaireResponseCreateSerializer(serializers.Serializer):
    questionnaire_id = serializers.IntegerField()
    parent_profile_id = serializers.IntegerField(required=False)
    child_profile_id = serializers.IntegerField(required=False)
    answers = AnswerInputSerializer(many=True)

    def validate(self, attrs):
        user = self.context["request"].user
        questionnaire = Questionnaire.objects.get(id=attrs["questionnaire_id"])
        attrs["questionnaire"] = questionnaire

        parent = None
        child = None

        if questionnaire.target == QuestionnaireTarget.PARENT:
            parent_id = attrs.get("parent_profile_id")
            if not parent_id:
                raise serializers.ValidationError("parent_profile_id is required for parent questionnaires.")
            parent = ParentProfile.objects.filter(id=parent_id, user=user).first()
            if not parent:
                raise serializers.ValidationError("Invalid parent profile.")
            if attrs.get("child_profile_id"):
                raise serializers.ValidationError("child_profile_id must not be set for parent questionnaire.")

        if questionnaire.target == QuestionnaireTarget.CHILD:
            child_id = attrs.get("child_profile_id")
            if not child_id:
                raise serializers.ValidationError("child_profile_id is required for child questionnaires.")
            child = ChildProfile.objects.filter(id=child_id, user=user).first()
            if not child:
                raise serializers.ValidationError("Invalid child profile.")
            if attrs.get("parent_profile_id"):
                raise serializers.ValidationError("parent_profile_id must not be set for child questionnaire.")

        attrs["parent_profile"] = parent
        attrs["child_profile"] = child
        return attrs

    def create(self, validated_data):
        request = self.context["request"]
        response = QuestionnaireResponse.objects.create(
            questionnaire=validated_data["questionnaire"],
            user=request.user,
            parent_profile=validated_data.get("parent_profile"),
            child_profile=validated_data.get("child_profile"),
        )
        answers_by_qid: dict[int, QuestionAnswer] = {}
        for item in validated_data["answers"]:
            question = Question.objects.get(id=item["question_id"], section__questionnaire=response.questionnaire)
            answer = QuestionAnswer.objects.create(
                response=response,
                question=question,
                value_text=item.get("value_text", ""),
                value_number=item.get("value_number"),
                value_bool=item.get("value_bool"),
                value_single_choice_id=item.get("value_single_choice_id"),
                raw_payload=item,
            )
            if item.get("value_multi_choice_ids"):
                answer.value_multi_choice.set(item["value_multi_choice_ids"])
            answers_by_qid[question.id] = answer

        AssessmentScoringService().compute_and_store_snapshot(response)
        return response


class QuestionnaireResponseListSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionnaireResponse
        fields = ("id", "questionnaire", "parent_profile", "child_profile", "submitted_at")
