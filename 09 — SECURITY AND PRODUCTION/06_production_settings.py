
"""
Production settings checklist for a Django application.
Read values from environment variables instead of hardcoding secrets.
"""

import os

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
DEBUG = False

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",")
    if host.strip()
]

if not SECRET_KEY:
    raise RuntimeError("DJANGO_SECRET_KEY must be configured.")

if not ALLOWED_HOSTS:
    raise RuntimeError("DJANGO_ALLOWED_HOSTS must be configured.")

# Set these in the real Django settings.py as appropriate:
# SECURE_SSL_REDIRECT = True
# SESSION_COOKIE_SECURE = True
# CSRF_COOKIE_SECURE = True
# SECURE_CONTENT_TYPE_NOSNIFF = True
#
# Before deployment, run:
# python manage.py check --deploy
