
import os

def get_required_secret(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"Required environment variable '{name}' is missing."
        )

    return value

def load_application_secrets():
    return {
        "secret_key": get_required_secret("DJANGO_SECRET_KEY"),
        "database_password": get_required_secret("DATABASE_PASSWORD"),
    }

if __name__ == "__main__":
    try:
        secrets = load_application_secrets()
        print("Required secrets are configured.")
        print(f"Loaded secret fields: {', '.join(secrets.keys())}")
    except RuntimeError as error:
        print(f"Configuration error: {error}")
