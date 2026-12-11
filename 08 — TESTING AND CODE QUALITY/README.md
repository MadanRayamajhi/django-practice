# 08 — Testing and Code Quality

This section contains Python and Django practice examples covering automated testing, API testing, test data generation, code coverage, and code quality tools.

## Topics Covered

### 01. Django TestCase
**File:** `01_django_testcase.py`

- Writing Django unit tests
- Testing functions with assertions
- Testing user creation and calculation results

### 02. Pytest and Pytest-Django
**File:** `02_pytest_django.py`

- Writing pytest functions
- Testing exceptions
- Parameterized testing
- Validating discount calculations

### 03. Model and View Tests
**File:** `03_model_and_view_tests.py`

- Testing Django model operations
- Testing password hashing
- Testing view responses
- Using Django's test client

### 04. API Tests
**File:** `04_api_tests.py`

- Testing REST API status codes
- Testing API endpoint responses
- Using Django REST Framework's API test client

### 05. Mocking and Fixtures
**File:** `05_mocking_and_fixtures.py`

- Mocking functions with `unittest.mock`
- Verifying function calls
- Preparing reusable test data with `setUp()`

### 06. Factories and Test Data
**File:** `06_factories_and_test_data.py`

- Generating test users
- Creating reusable test data with `factory_boy`
- Testing generated Django model instances

### 07. Test Coverage
**File:** `07_coverage_example.py`

- Testing average calculations
- Handling invalid input
- Checking passing scores
- Measuring test coverage

### 08. Linting, Formatting, and Type Checking
**File:** `08_code_quality.py`

- Using Python type hints
- Writing readable and maintainable functions
- Validating input values
- Formatting price values

## Installation

Install the packages needed for the relevant examples:

```bash
pip install Django
pip install pytest pytest-django
pip install djangorestframework
pip install factory_boy coverage
pip install ruff mypy
```

## Running Tests

Run Django tests from your Django project root:

```bash
python manage.py test
```

Run pytest:

```bash
pytest
```

Run a specific pytest file:

```bash
pytest "08 — TESTING AND CODE QUALITY/02_pytest_django.py"
```

## Measuring Coverage

```bash
coverage run manage.py test
coverage report -m
coverage html
```

Open `htmlcov/index.html` to inspect the coverage report.

## Code Quality Checks

Check code using Ruff:

```bash
ruff check .
```

Format Python files:

```bash
ruff format .
```

Run MyPy:

```bash
mypy .
```

## Requirements and Notes

- Some examples require an existing Django project and configured settings.
- Model and view tests may require valid URL names and installed applications.
- API tests require Django REST Framework and configured API endpoints.
- Factory examples require `factory_boy`.
- Coverage commands using `manage.py` must be executed from the Django project root.
- These files are independent learning examples, not a complete Django application.

## Learning Goal

Develop practical skills in automated testing, debugging, API validation, test data generation, coverage measurement, and maintaining reliable Python and Django code.
