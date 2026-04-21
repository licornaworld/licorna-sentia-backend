from __future__ import annotations

from django.db import models

from apps.common.models import TimeStampedModel
from apps.profiles.models import ChildProfile, ParentProfile
from apps.questionnaires.models import Question, QuestionChoice, Questionnaire, QuestionnaireResponse, QuestionnaireTarget


class AssessmentDimension(TimeStampedModel):
    target = models.CharField(max_length=20, choices=QuestionnaireTarget.choices)
    code = models.CharField(max_length=120)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    class Meta:
        unique_together = ("target", "code")


class AssessmentSubdimension(TimeStampedModel):
    dimension = models.ForeignKey(AssessmentDimension, on_delete=models.CASCADE, related_name="subdimensions")
    code = models.CharField(max_length=120)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)


class QuestionnaireScoringRule(TimeStampedModel):
    questionnaire = models.ForeignKey(Questionnaire, on_delete=models.CASCADE, related_name="scoring_rules")
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="scoring_rules")
    dimension = models.ForeignKey(AssessmentDimension, on_delete=models.CASCADE, related_name="scoring_rules")
    subdimension = models.ForeignKey(AssessmentSubdimension, on_delete=models.SET_NULL, null=True, blank=True, related_name="scoring_rules")
    choice = models.ForeignKey(QuestionChoice, on_delete=models.SET_NULL, null=True, blank=True)
    weight = models.FloatField(default=1.0)
    score_multiplier = models.FloatField(default=1.0)
    config = models.JSONField(default=dict, blank=True)


class ProfileAssessmentSnapshot(TimeStampedModel):
    questionnaire_response = models.ForeignKey(QuestionnaireResponse, on_delete=models.CASCADE, related_name="assessment_snapshots")
    questionnaire = models.ForeignKey(Questionnaire, on_delete=models.CASCADE, related_name="assessment_snapshots")
    parent_profile = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, null=True, blank=True, related_name="assessment_snapshots")
    child_profile = models.ForeignKey(ChildProfile, on_delete=models.CASCADE, null=True, blank=True, related_name="assessment_snapshots")
    target = models.CharField(max_length=20, choices=QuestionnaireTarget.choices)
    engine_version = models.CharField(max_length=20, default="v1")
    scores = models.JSONField(default=dict)
    explanations = models.JSONField(default=dict)

    class Meta:
        indexes = [models.Index(fields=["target", "created_at"])]
