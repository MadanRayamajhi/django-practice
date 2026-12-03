# Django Media Files Practice

# settings.py
#
# MEDIA_URL = "media/"
# MEDIA_ROOT = BASE_DIR / "media"

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

print("Media URL:", MEDIA_URL)
print("Media root:", MEDIA_ROOT)

# Example model:
#
# from django.db import models
#
# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     image = models.ImageField(upload_to="products/")
#
# Example template:
#
# {% if product.image %}
#     <img src="{{ product.image.url }}" alt="{{ product.name }}">
# {% endif %}
#
# Install Pillow for ImageField support:
# python -m pip install Pillow