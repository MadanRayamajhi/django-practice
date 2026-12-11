from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.files.storage import default_storage


ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}
MAX_FILE_SIZE = 5 * 1024 * 1024


def save_uploaded_file(uploaded_file):
    extension = Path(uploaded_file.name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValidationError("Unsupported file type.")

    if uploaded_file.size > MAX_FILE_SIZE:
        raise ValidationError("File size must not exceed 5 MB.")

    filename = Path(uploaded_file.name).name
    return default_storage.save(f"uploads/{filename}", uploaded_file)