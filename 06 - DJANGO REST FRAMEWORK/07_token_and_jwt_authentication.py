"""
Django REST Framework Token and JWT Authentication setup.

Install:
pip install djangorestframework djangorestframework-simplejwt

Add to settings.py:

INSTALLED_APPS = [
    # Existing apps...
    "rest_framework",
    "rest_framework.authtoken",
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.TokenAuthentication",
    ],
}

Add to urls.py:

from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("api/token/", obtain_auth_token, name="api_token"),
    path("api/jwt/token/", TokenObtainPairView.as_view(), name="jwt_token"),
    path("api/jwt/refresh/", TokenRefreshView.as_view(), name="jwt_refresh"),
]

Then run:
python manage.py migrate

Use JWT or token authentication as appropriate for your project.
Keep credentials private and use HTTPS in production.
"""