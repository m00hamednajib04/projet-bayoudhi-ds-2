from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from strawberry.django.views import GraphQLView

from tunisovereign_core.api_rest import (
    UserRegistrationView,
    SovereignTokenObtainPairView,
    CohortViewSet,
    SkillStandardViewSet,
    ProjectSubmissionViewSet,
    AuditFindingViewSet,
    VerifiableCredentialReceiptViewSet,
    skills_audit_webhook,
)
from tunisovereign_core.schema_graphql import schema, get_graphql_context

router = DefaultRouter()
router.register(r"cohorts", CohortViewSet, basename="cohort")
router.register(r"skills", SkillStandardViewSet, basename="skill")
router.register(r"submissions", ProjectSubmissionViewSet, basename="submission")
router.register(r"audit-findings", AuditFindingViewSet, basename="audit-finding")
router.register(r"credentials", VerifiableCredentialReceiptViewSet, basename="credential")

urlpatterns = [
    path("admin/", admin.site.urls),
    # 1. Custom SimpleJWT Authentication Endpoints (Track 06)
    path("api/auth/register/", UserRegistrationView.as_view(), name="user_register"),
    path("api/auth/login/", SovereignTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # 2. REST API Layer with Filters & Granular Permissions
    path("api/v1/", include(router.urls)),
    path("api/v1/skills-audit-trigger/", skills_audit_webhook, name="skills_audit_webhook"),
    # 3. Strawberry GraphQL API with per-request DataLoader Context (Zero N+1)
    path(
        "graphql/",
        GraphQLView.as_view(schema=schema, get_context=get_graphql_context),
        name="graphql",
    ),
]
