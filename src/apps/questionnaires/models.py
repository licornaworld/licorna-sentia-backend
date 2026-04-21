from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel
from apps.profiles.models import ChildProfile, ParentProfile


class QuestionnaireTarget(models.TextChoices):
    PARENT = "parent", "Parent"
    CHILD = "child", "Child"


class QuestionType(models.TextChoices):
    SINGLE_CHOICE = "single_choice", "Single Choice"
    MULTI_CHOICE = "multi_choice", "Multi Choice"
    TEXT = "text", "Text"
    NUMBER = "number", "Number"
    BOOLEAN = "boolean", "Boolean"
    SCALE = "scale", "Scale"


class Questionnaire(TimeStampedModel):
    code = models.CharField(max_length=120, unique=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    target = models.CharField(max_length=20, choices=QuestionnaireTarget.choices)
    is_active = models.BooleanField(default=True)
    version = models.PositiveIntegerField(default=1)


class QuestionnaireSection(TimeStampedModel):
    questionnaire = models.ForeignKey(Questionnaire, on_delete=models.CASCADE, related_name="sections")
    title = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]


class Question(TimeStampedModel):
    section = models.ForeignKey(QuestionnaireSection, on_delete=models.CASCADE, related_name="questions")
    code = models.CharField(max_length=120)
    text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QuestionType.choices)
    is_required = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        unique_together = ("section", "code")
        ordering = ["order", "id"]


class QuestionChoice(TimeStampedModel):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="choices")
    value = models.CharField(max_length=100)
    label = models.CharField(max_length=255)
    weight = models.FloatField(default=0)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]


class QuestionnaireResponse(TimeStampedModel):
    questionnaire = models.ForeignKey(Questionnaire, on_delete=models.CASCADE, related_name="responses")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="questionnaire_responses")
    parent_profile = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, null=True, blank=True, related_name="questionnaire_responses")
    child_profile = models.ForeignKey(ChildProfile, on_delete=models.CASCADE, null=True, blank=True, related_name="questionnaire_responses")
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["user", "submitted_at"])]


class QuestionAnswer(TimeStampedModel):
    response = models.ForeignKey(QuestionnaireResponse, on_delete=models.CASCADE, related_name="answers")
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answers")
    value_text = models.TextField(blank=True)
    value_number = models.FloatField(null=True, blank=True)
    value_bool = models.BooleanField(null=True, blank=True)
    value_single_choice = models.ForeignKey(QuestionChoice, null=True, blank=True, on_delete=models.SET_NULL, related_name="single_choice_answers")
    value_multi_choice = models.ManyToManyField(QuestionChoice, related_name="multi_choice_answers", blank=True)
    raw_payload = models.JSONField(default=dict, blank=True)
