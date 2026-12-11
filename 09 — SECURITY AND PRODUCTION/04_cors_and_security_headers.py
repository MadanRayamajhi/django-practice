
"""
Django settings practice for CORS and security headers.

Install django-cors-headers if cross-origin access is required:
pip install django-cors-headers
"""

# Add to INSTALLED_APPS:
# "corsheaders",

# Add near the top of MIDDLEWARE:
# "corsheaders.middleware.CorsMiddleware",

# Allow only trusted frontend origins:
CORS_ALLOWED_ORIGINS = [
    "https://example.com",
]

# Recommended production security settings:
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"

# Enable HTTPS-related settings only when HTTPS is correctly configured:
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Configure trusted origins separately for Django CSRF protection:
CSRF_TRUSTED_ORIGINS = [
    "https://example.com",
]
