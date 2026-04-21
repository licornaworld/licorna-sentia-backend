from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.questionnaires.models import Questionnaire, QuestionnaireResponse
from apps.questionnaires.serializers import (
    QuestionnaireResponseCreateSerializer,
    QuestionnaireResponseListSerializer,
    QuestionnaireSerializer,
)


class QuestionnaireViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    serializer_class = QuestionnaireSerializer

    def get_queryset(self):
        return Questionnaire.objects.filter(is_active=True).prefetch_related("sections__questions__choices")


class QuestionnaireResponseViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, viewsets.GenericViewSet):
    def get_serializer_class(self):
        return QuestionnaireResponseCreateSerializer if self.action == "create" else QuestionnaireResponseListSerializer

    def get_queryset(self):
        return QuestionnaireResponse.objects.filter(user=self.request.user).order_by("-submitted_at")

    @action(detail=True, methods=["get"])
    def answers(self, request, pk=None):
        response = self.get_queryset().get(pk=pk)
        payload = [
            {
                "question_id": answer.question_id,
                "question": answer.question.text,
                "value_text": answer.value_text,
                "value_number": answer.value_number,
                "value_bool": answer.value_bool,
                "single_choice_id": answer.value_single_choice_id,
                "multi_choice_ids": list(answer.value_multi_choice.values_list("id", flat=True)),
            }
            for answer in response.answers.select_related("question", "value_single_choice").prefetch_related("value_multi_choice")
        ]
        return Response(payload)
