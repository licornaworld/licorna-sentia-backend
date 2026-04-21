from django.contrib import admin

from apps.assessments.models import (
    AssessmentDimension,
    AssessmentSubdimension,
    ProfileAssessmentSnapshot,
    QuestionnaireScoringRule,
)

admin.site.register(AssessmentDimension)
admin.site.register(AssessmentSubdimension)
admin.site.register(QuestionnaireScoringRule)
admin.site.register(ProfileAssessmentSnapshot)
