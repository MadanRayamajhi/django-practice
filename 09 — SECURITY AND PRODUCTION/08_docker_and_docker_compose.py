
"""
Docker deployment practice reference for Django.

Example Dockerfile:
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]

Example docker-compose.yml:
services:
  web:
    build: .
    command: gunicorn config.wsgi:application --bind 0.0.0.0:8000
    ports:
      - "8000:8000"
    env_file:
      - .env
"""

DOCKER_BEST_PRACTICES = [
    "Use a small, maintained base image.",
    "Keep .env files and secrets out of Git.",
    "Add .env, .venv, __pycache__, and database files to .dockerignore.",
    "Use a production WSGI server such as Gunicorn.",
    "Use a persistent volume for data that must survive container replacement.",
    "Do not run production containers in Django DEBUG mode.",
]

if __name__ == "__main__":
    for practice in DOCKER_BEST_PRACTICES:
        print(f"- {practice}")
