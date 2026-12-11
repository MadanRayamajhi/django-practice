
import os

# Read configuration from environment variables.
DEBUG = os.getenv("DJANGO_DEBUG", "False").lower() == "true"
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "")
DATABASE_NAME = os.getenv("DATABASE_NAME", "django_db")

def display_configuration():
    print(f"Debug mode: {DEBUG}")
    print(f"Database name: {DATABASE_NAME}")
    print(f"Secret key configured: {bool(SECRET_KEY)}")

if __name__ == "__main__":
    display_configuration()
