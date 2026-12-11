
"""
Django security practice:
- CSRF: protect state-changing requests.
- XSS: escape untrusted content in templates.
- SQL injection: use parameterized queries or the Django ORM.
"""

from django.db import connection


def search_users(username: str):
    # Safe: user input is passed separately as a query parameter.
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT id, username FROM auth_user WHERE username = %s",
            [username],
        )
        return cursor.fetchall()


# In Django templates, use normal variable output:
# {{ user_input }}
# Avoid marking untrusted input as safe with: {{ user_input|safe }}
#
# For forms that use Django templates, keep the CSRF token:
# {% csrf_token %}
#
# Do not disable CSRF middleware to fix a CSRF error.
