"""
Install:
pip install drf-spectacular

Add to settings.py:

INSTALLED_APPS = [
    # Existing apps...
    "drf_spectacular",
]

REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS":
        "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Product API",
    "DESCRIPTION": "API documentation for the project",
    "VERSION": "1.0.0",
}

Add to urls.py:

from django.urls import path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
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

Documentation:
Schema: /api/schema/
Swagger UI: /api/docs/
ReDoc: /api/redoc/
"""