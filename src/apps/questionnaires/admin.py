from django.contrib import admin

from apps.questionnaires.models import (
    Question,
    QuestionAnswer,
    QuestionChoice,
    Questionnaire,
    QuestionnaireResponse,
    QuestionnaireSection,
)

admin.site.register(Questionnaire)
admin.site.register(QuestionnaireSection)
admin.site.register(Question)
admin.site.register(QuestionChoice)
admin.site.register(QuestionnaireResponse)
admin.site.register(QuestionAnswer)
