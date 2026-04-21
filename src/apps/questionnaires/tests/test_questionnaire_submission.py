import datetime

import pytest
from apps.assessments.models import AssessmentDimension, QuestionnaireScoringRule
from apps.profiles.models import ChildProfile, ParentProfile
from apps.questionnaires.models import Question, QuestionChoice, Questionnaire, QuestionnaireSection, QuestionnaireTarget, QuestionType
from apps.users.models import User
from rest_framework.test import APIClient


@pytest.mark.django_db
def test_questionnaire_target_validation_and_assessment_generation():
    user = User.objects.create_user(email="owner@example.com", password="StrongPass123!")
    parent = ParentProfile.objects.create(user=user, display_name="Parent")
    child = ChildProfile.objects.create(user=user, first_name="Kid", birth_date=datetime.date(2018, 1, 1))

    questionnaire = Questionnaire.objects.create(code="q1", title="Q1", target=QuestionnaireTarget.PARENT)
    section = QuestionnaireSection.objects.create(questionnaire=questionnaire, title="S", order=1)
    question = Question.objects.create(section=section, code="Q1", text="How?", question_type=QuestionType.NUMBER)
    dimension = AssessmentDimension.objects.create(target=QuestionnaireTarget.PARENT, code="communication", name="Communication")
    QuestionnaireScoringRule.objects.create(questionnaire=questionnaire, question=question, dimension=dimension, weight=1)

    client = APIClient()
    client.force_authenticate(user=user)

    invalid = client.post(
        "/api/questionnaire-responses/",
        {"questionnaire_id": questionnaire.id, "child_profile_id": child.id, "answers": [{"question_id": question.id, "value_number": 4}]},
        format="json",
    )
    assert invalid.status_code == 400

    valid = client.post(
        "/api/questionnaire-responses/",
        {"questionnaire_id": questionnaire.id, "parent_profile_id": parent.id, "answers": [{"question_id": question.id, "value_number": 4}]},
        format="json",
    )
    assert valid.status_code == 201
