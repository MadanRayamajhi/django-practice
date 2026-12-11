# django-practice
Django practice exercises, examples, and mini projects.
# Django Practice

A structured Python and Django learning repository covering Django fundamentals, frontend templates, databases, CRUD operations, authentication, REST APIs, advanced Django concepts, testing, security, and production deployment.

## About This Repository

This repository contains organized practice examples designed to build practical Django development skills, from beginner concepts to production-oriented application development.

Each section focuses on a specific area of Django and Python. The numbered topics provide a structured learning path for practicing individual concepts and gradually developing more complete applications.

## Learning Roadmap

### 01 — Django Fundamentals

Learn Python fundamentals and the core concepts required to build Django applications.

- `01_python_revision/` — Python fundamentals and revision
- `02_django_installation/` — Django installation and environment setup
- `03_project_and_app_setup/` — Creating projects and applications
- `04_settings_and_configuration/` — Django settings and configuration
- `05_url_routing/` — URL patterns and routing
- `06_views_function_based/` — Function-based views
- `07_views_class_based/` — Class-based views
- `08_request_response_cycle/` — HTTP request and response lifecycle
- `09_django_admin/` — Django administration panel

### 02 — Templates and Frontend

Learn how to build dynamic user interfaces using Django templates and frontend tools.

- `01_template_language/` — Template syntax, variables, tags, and filters
- `02_template_inheritance/` — Template inheritance and reusable layouts
- `03_static_files/` — CSS, JavaScript, and static assets
- `04_media_files/` — User-uploaded media
- `05_forms_and_validation/` — Forms and input validation
- `06_bootstrap_integration/` — Bootstrap integration
- `07_pagination_and_search/` — Pagination and search functionality

### 03 — Models and Database

Understand relational data modeling, database queries, and performance optimization.

- `01_model_fields/` — Django model fields
- `02_migrations/` — Database migrations
- `03_relationships_foreignkey_onetoone_manytomany/` — Model relationships
- `04_queryset_and_orm/` — QuerySets and Django ORM
- `05_filtering_and_ordering/` — Filtering and ordering records
- `06_aggregation_and_annotation/` — Aggregation and annotation
- `07_transactions_and_atomic/` — Database transactions
- `08_indexes_and_constraints/` — Indexes and database constraints
- `09_sql_and_postgresql/` — SQL and PostgreSQL fundamentals
- `10_database_optimization/` — Database query optimization

### 04 — CRUD and Business Logic

Practice implementing data operations and organizing application logic.

- `01_create_records/` — Creating records
- `02_read_and_list/` — Reading and listing records
- `03_update_records/` — Updating records
- `04_delete_records/` — Deleting records
- `05_class_based_generic_views/` — Generic class-based views
- `06_service_layer/` — Service-layer architecture
- `07_custom_managers_and_querysets/` — Custom managers and QuerySets
- `08_signals_and_model_methods/` — Model methods and signals

### 05 — Authentication and Authorization

Learn how to manage users, sessions, permissions, and access control.

- `01_custom_user_model/` — Custom user models
- `02_registration_and_login/` — User registration and login
- `03_logout_and_sessions/` — Logout and session management
- `04_password_reset/` — Password reset workflows
- `05_permissions_and_groups/` — Permissions and groups
- `06_role_based_access_control/` — Role-based access control
- `07_social_authentication/` — Social login and authentication
- `08_security_middleware/` — Authentication and security middleware

### 06 — Django REST Framework

Build REST APIs with serialization, authentication, permissions, and documentation.

- `01_api_setup/` — REST API setup
- `02_serializers/` — Serializers and data validation
- `03_function_based_api_views/` — Function-based API views
- `04_api_view_and_generic_views/` — APIView and generic views
- `05_viewsets_and_routers/` — ViewSets and routers
- `06_crud_rest_api/` — CRUD REST APIs
- `07_token_and_jwt_authentication/` — Token and JWT authentication
- `08_permissions_and_throttling/` — API permissions and throttling
- `09_filtering_search_ordering/` — Filtering, searching, and ordering
- `10_pagination/` — API pagination
- `11_nested_serializers/` — Nested serializers
- `12_api_versioning/` — API versioning
- `13_openapi_swagger_documentation/` — OpenAPI and Swagger documentation
- `14_api_error_handling/` — API error handling

### 07 — Advanced Django

Explore asynchronous processing, background tasks, caching, and scalable application design.

- `01_middleware/` — Custom middleware
- `02_signals_and_event_handling/` — Signals and event handling
- `03_caching/` — Caching strategies
- `04_async_views_and_tasks/` — Asynchronous views and tasks
- `05_celery_and_redis/` — Background tasks with Celery and Redis
- `06_file_uploads_and_storage/` — File uploads and storage
- `07_email_integration/` — Email integration
- `08_websockets_and_channels/` — WebSockets and Django Channels
- `09_concurrency_and_transactions/` — Concurrency and transaction management
- `10_performance_and_n_plus_one/` — Performance optimization and N+1 queries
- `11_multitenancy_patterns/` — Multi-tenant application patterns

### 08 — Testing and Code Quality

Practice automated testing, test data management, code coverage, and code quality tools.

- `01_django_testcase/` — Django TestCase
- `02_pytest_and_pytest_django/` — Pytest and pytest-django
- `03_model_and_view_tests/` — Model and view testing
- `04_api_tests/` — REST API testing
- `05_mocking_and_fixtures/` — Mocking and fixtures
- `06_factories_and_test_data/` — Factories and test data
- `07_coverage/` — Test coverage
- `08_linting_formatting_and_type_checking/` — Linting, formatting, and type checking

### 09 — Security and Production

Learn secure configuration, deployment infrastructure, logging, and CI/CD workflows.

- `01_environment_variables/` — Environment variables
- `02_secrets_management/` — Secure secrets management
- `03_csrf_xss_sql_injection/` — CSRF, XSS, and SQL injection prevention
- `04_cors_and_security_headers/` — CORS and security headers
- `05_logging_and_monitoring/` — Logging and monitoring
- `06_production_settings/` — Production settings
- `07_gunicorn_and_nginx/` — Gunicorn and Nginx deployment
- `08_docker_and_docker_compose/` — Docker and Docker Compose
- `09_ci_cd_github_actions/` — CI/CD with GitHub Actions

## Technologies and Tools

- **Language:** Python
- **Backend Framework:** Django
- **API Development:** Django REST Framework
- **Database:** SQLite, PostgreSQL, SQL
- **Authentication:** Django Authentication, Token Authentication, JWT
- **Frontend:** HTML, CSS, JavaScript, Bootstrap, Django Templates
- **Testing:** Django TestCase, Pytest, pytest-django, Coverage
- **Code Quality:** Ruff, Mypy
- **Background Tasks:** Celery, Redis
- **Deployment:** Gunicorn, Nginx, Docker, Docker Compose
- **CI/CD:** GitHub Actions
- **Version Control:** Git and GitHub

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/MadanRayamajhi/django-practice.git
cd django-practice
```

### 2. Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Django

```bash
python -m pip install --upgrade pip
pip install django
```

Install any additional dependencies required by an individual example before running it.

### 4. Run a Django Project

From the directory containing the relevant `manage.py` file:

```bash
python manage.py check
python manage.py migrate
python manage.py runserver
```

Not every practice file is a standalone Django project. Some examples require an existing project, configured database, installed packages, or additional settings.

## Recommended Learning Approach

1. Start with Django Fundamentals.
2. Practice templates, forms, and frontend integration.
3. Learn models, relationships, and database queries.
4. Implement CRUD operations and business logic.
5. Add authentication, permissions, and authorization.
6. Build REST APIs with Django REST Framework.
7. Explore advanced Django features and architecture.
8. Write automated tests and improve code quality.
9. Apply security practices and learn production deployment.

## Goals

- Strengthen Python and Django fundamentals.
- Develop practical backend development skills.
- Understand REST API design and implementation.
- Write maintainable, tested, and secure code.
- Learn deployment and production engineering fundamentals.
- Build a strong foundation for professional Python/Django projects.

## Author

**Madan Rayamajhi**

- GitHub: [MadanRayamajhi](https://github.com/MadanRayamajhi)
- LinkedIn: [Madan Rayamajhi](https://www.linkedin.com/in/madan-rayamajhi)

---

This repository is intended for continuous learning and hands-on practice. Examples and configurations may evolve as new concepts are added and existing implementations are improved.
