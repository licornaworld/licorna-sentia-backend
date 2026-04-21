from __future__ import annotations

from collections import defaultdict

from apps.assessments.models import ProfileAssessmentSnapshot, QuestionnaireScoringRule
from apps.questionnaires.models import QuestionAnswer, QuestionnaireResponse


class AssessmentScoringService:
    """Computes normalized scores from questionnaire answers and scoring rules."""

    def compute_and_store_snapshot(self, response: QuestionnaireResponse) -> ProfileAssessmentSnapshot:
        answers = (
            QuestionAnswer.objects.filter(response=response)
            .select_related("question", "value_single_choice")
            .prefetch_related("value_multi_choice")
        )
        rules = QuestionnaireScoringRule.objects.filter(questionnaire=response.questionnaire).select_related("dimension", "choice")
        score_sum: dict[str, float] = defaultdict(float)
        weight_sum: dict[str, float] = defaultdict(float)
        explanations: dict[str, list[dict]] = defaultdict(list)

        answers_by_question: dict[int, list[QuestionAnswer]] = defaultdict(list)
        for answer in answers:
            answers_by_question[answer.question_id].append(answer)

        for rule in rules:
            for answer in answers_by_question.get(rule.question_id, []):
                contribution = 0.0
                if rule.choice_id and answer.value_single_choice_id == rule.choice_id:
                    contribution = rule.choice.weight
                elif rule.choice_id and answer.value_multi_choice.filter(id=rule.choice_id).exists():
                    contribution = rule.choice.weight
                elif answer.value_number is not None:
                    contribution = answer.value_number
                elif answer.value_bool is not None:
                    contribution = 1.0 if answer.value_bool else 0.0
                elif answer.value_text:
                    contribution = float(min(len(answer.value_text.split()) / 20, 1))

                final = contribution * rule.score_multiplier * rule.weight
                key = rule.dimension.code
                score_sum[key] += final
                weight_sum[key] += max(rule.weight, 1.0)
                explanations[key].append(
                    {
                        "question_id": answer.question_id,
                        "rule_id": rule.id,
                        "contribution": final,
                    }
                )

        normalized_scores = {
            key: round(max(min((value / weight_sum[key]) * 100, 100), 0), 2) for key, value in score_sum.items()
        }

        return ProfileAssessmentSnapshot.objects.create(
            questionnaire_response=response,
            questionnaire=response.questionnaire,
            parent_profile=response.parent_profile,
            child_profile=response.child_profile,
            target=response.questionnaire.target,
            scores=normalized_scores,
            explanations=explanations,
        )
