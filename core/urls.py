from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (SpectacularAPIView, SpectacularRedocView,
                                   SpectacularSwaggerView)

from core.api.views import ExampleMessageView, HealthCheckView, HomeView

urlpatterns = [
    path("admin/", admin.site.urls),
    # API endpoints
    path("api/", HomeView.as_view(), name="api-home"),
    path("api/health/", HealthCheckView.as_view(), name="health-check"),
    path("", ExampleMessageView.as_view(), name="messages"),
    path("api/users/", include("users.urls")),
    # API Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
