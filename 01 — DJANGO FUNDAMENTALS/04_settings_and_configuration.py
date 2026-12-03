from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

STATIC_URL = "static/"
MEDIA_URL = "media/"
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

print("Base directory:", BASE_DIR)
print("Static URL:", STATIC_URL)
print("Media URL:", MEDIA_URL)
print("Debug:", DEBUG)

# These are practice examples.
# Apply actual settings in your Django settings.py.
# Never enable DEBUG in production.