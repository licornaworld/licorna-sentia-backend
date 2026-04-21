from django.core.management.base import BaseCommand

from apps.assessments.models import AssessmentDimension, QuestionnaireScoringRule
from apps.questionnaires.models import (
    Question,
    QuestionChoice,
    Questionnaire,
    QuestionnaireSection,
    QuestionnaireTarget,
    QuestionType,
)


class Command(BaseCommand):
    help = "Seed baseline questionnaire + dimensions + scoring rules"

    def handle(self, *args, **options):
        questionnaire, _ = Questionnaire.objects.get_or_create(
            code="parent_baseline_v1",
            defaults={
                "title": "Parent baseline questionnaire",
                "target": QuestionnaireTarget.PARENT,
                "description": "Initial reflective questionnaire for parenting support.",
            },
        )
        section, _ = QuestionnaireSection.objects.get_or_create(questionnaire=questionnaire, title="Daily dynamics", order=1)
        q1, _ = Question.objects.get_or_create(
            section=section,
            code="Q_PARENT_BOUNDARY",
            defaults={"text": "How consistently do you set boundaries?", "question_type": QuestionType.SCALE, "metadata": {"min": 1, "max": 5}},
        )
        q2, _ = Question.objects.get_or_create(
            section=section,
            code="Q_PARENT_LISTEN",
            defaults={"text": "How often do you practice active listening?", "question_type": QuestionType.SCALE, "metadata": {"min": 1, "max": 5}},
        )

        dim1, _ = AssessmentDimension.objects.get_or_create(
            target=QuestionnaireTarget.PARENT,
            code="communication",
            defaults={"name": "Communication", "description": "Listening and message clarity"},
        )
        dim2, _ = AssessmentDimension.objects.get_or_create(
            target=QuestionnaireTarget.PARENT,
            code="supervision_discipline",
            defaults={"name": "Supervision and discipline", "description": "Boundaries and structure"},
        )

        QuestionnaireScoringRule.objects.get_or_create(questionnaire=questionnaire, question=q1, dimension=dim2, defaults={"weight": 1.0})
        QuestionnaireScoringRule.objects.get_or_create(questionnaire=questionnaire, question=q2, dimension=dim1, defaults={"weight": 1.0})

        for question in (q1, q2):
            for i in range(1, 6):
                QuestionChoice.objects.get_or_create(
                    question=question,
                    value=str(i),
                    defaults={"label": str(i), "weight": float(i), "order": i},
                )

        self.stdout.write(self.style.SUCCESS("Seed data created/updated successfully"))
