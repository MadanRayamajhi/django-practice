from pathlib import Path
from django.core.files.storage import default_storage
from django.core.exceptions import ValidationError


ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}
MAX_FILE_SIZE = 5 * 1024 * 1024


def validate_file(uploaded_file):
    extension = Path(uploaded_file.name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError("Unsupported file extension.")

    if uploaded_file.size > MAX_FILE_SIZE:
        raise ValidationError("File size must not exceed 5 MB.")

    return True


def save_uploaded_file(uploaded_file):
    validate_file(uploaded_file)
    return default_storage.save(
        f"uploads/{uploaded_file.name}",
        uploaded_file,
    )