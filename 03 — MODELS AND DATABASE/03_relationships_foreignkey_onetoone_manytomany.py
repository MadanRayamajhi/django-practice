# Django Model Relationships Practice

# models.py
#
# from django.conf import settings
# from django.db import models
#
# class Category(models.Model):
#     name = models.CharField(max_length=100)
#
# class Product(models.Model):
#     category = models.ForeignKey(
#         Category,
#         on_delete=models.CASCADE,
#         related_name="products",
#     )
#     name = models.CharField(max_length=100)
#
# class Profile(models.Model):
#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE,
#     )
#     bio = models.TextField(blank=True)
#
# class Tag(models.Model):
#     name = models.CharField(max_length=50)
#
# class Article(models.Model):
#     title = models.CharField(max_length=200)
#     tags = models.ManyToManyField(
#         Tag,
#         related_name="articles",
#         blank=True,
#     )

relationships = {
    "ForeignKey": "Many records can reference one record.",
    "OneToOneField": "One record relates to one other record.",
    "ManyToManyField": "Many records can relate to many records.",
}

for relationship, explanation in relationships.items():
    print(f"{relationship}: {explanation}")