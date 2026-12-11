# 09 — Security and Production

This section covers Django security, production configuration, deployment, and CI/CD practices.

## Topics Covered

| File | Topic |
|---|---|
| `01_environment_variables.py` | Environment variables and application configuration |
| `02_secrets_management.py` | Secure handling of secrets |
| `03_csrf_xss_sql_injection.py` | CSRF, XSS, and SQL injection prevention |
| `04_cors_and_security_headers.py` | CORS and security headers |
| `05_logging_and_monitoring.py` | Logging and error monitoring |
| `06_production_settings.py` | Production settings and deployment checks |
| `07_gunicorn_and_nginx.py` | Gunicorn and Nginx configuration |
| `08_docker_and_docker_compose.py` | Containerization and Docker Compose |
| `09_ci_cd_github_actions.py` | GitHub Actions CI/CD workflow |

## Learning Objectives

- Read configuration from environment variables.
- Keep secrets out of source control.
- Understand common web application vulnerabilities.
- Configure CORS and security-related HTTP headers.
- Implement useful application logging.
- Prepare Django settings for production.
- Understand WSGI deployment with Gunicorn and Nginx.
- Learn Docker-based deployment concepts.
- Automate checks and tests using GitHub Actions.

## Requirements

Python 3.12 or a compatible version, Django, and the dependencies required by the individual examples.

Some examples are configuration references rather than standalone Django applications. Django-specific examples may require an existing Django project and database.

## Important Security Practices

- Never commit production secrets or `.env` files.
- Set `DEBUG = False` in production.
- Configure `ALLOWED_HOSTS` and trusted CSRF origins for your actual deployment.
- Use parameterized queries or Django ORM instead of constructing SQL with user input.
- Enable HTTPS before enforcing HTTPS-only settings.
- Run `python manage.py check --deploy` before deployment.

## Practice

Review each file, adapt its examples to a Django project, and test the configuration in a safe development environment before deploying it to production.