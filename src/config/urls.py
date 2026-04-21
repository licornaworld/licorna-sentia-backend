from __future__ import annotations

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter

from apps.assessments.views import ProfileAssessmentSnapshotViewSet
from apps.chat.views import ChatSessionViewSet, LiveKitTokenView
from apps.profiles.views import ChildProfileViewSet, ParentProfileViewSet
from apps.questionnaires.views import QuestionnaireResponseViewSet, QuestionnaireViewSet

router = DefaultRouter()
router.register("parent-profiles", ParentProfileViewSet, basename="parent-profile")
router.register("child-profiles", ChildProfileViewSet, basename="child-profile")
router.register("questionnaires", QuestionnaireViewSet, basename="questionnaire")
router.register("questionnaire-responses", QuestionnaireResponseViewSet, basename="questionnaire-response")
router.register("assessment-snapshots", ProfileAssessmentSnapshotViewSet, basename="assessment-snapshot")
router.register("chat-sessions", ChatSessionViewSet, basename="chat-session")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.users.urls")),
    path("api/integrations/livekit/token/", LiveKitTokenView.as_view(), name="livekit-token"),
    path("api/", include(router.urls)),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/health/", include("apps.common.urls")),
]
