from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from strawberry.django.views import GraphQLView

from tunisovereign_core.api_rest import (
    SovereignTokenObtainPairView,
    CooperativeUnitViewSet,
    TelemetryReadingViewSet,
    AnomalyAndForecastEventViewSet,
    OnChainZKReceiptViewSet,
    darja_intent_webhook,
    external_context_webhook,
)
from tunisovereign_core.schema_graphql import schema

router = DefaultRouter()
router.register(r"cooperatives", CooperativeUnitViewSet, basename="cooperative")
router.register(r"telemetry", TelemetryReadingViewSet, basename="telemetry")
router.register(r"anomalies", AnomalyAndForecastEventViewSet, basename="anomaly")
router.register(r"zk-receipts", OnChainZKReceiptViewSet, basename="zk-receipt")

urlpatterns = [
    path("admin/", admin.site.urls),
    # JWT Authentication Endpoints with Role & Governorate claims
    path("api/auth/login/", SovereignTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # REST API Layer
    path("api/v1/", include(router.urls)),
    path("api/v1/darja-intent/", darja_intent_webhook, name="darja_intent_webhook"),
    path("api/v1/external-context/", external_context_webhook, name="external_context_webhook"),
    # Strawberry GraphQL Layer (with DataLoader batching)
    path("graphql/", GraphQLView.as_view(schema=schema), name="graphql"),
]

