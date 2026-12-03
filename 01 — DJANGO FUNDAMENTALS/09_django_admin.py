# Django Admin Practice
# Put the model in your app's models.py
# and the registration code in your app's admin.py.

# models.py:
#
# from django.db import models
#
# class Book(models.Model):
#     title = models.CharField(max_length=200)
#     author = models.CharField(max_length=100)
#
#     def __str__(self):
#         return self.title

# admin.py:
#
# from django.contrib import admin
# from .models import Book
#
# @admin.register(Book)
# class BookAdmin(admin.ModelAdmin):
#     list_display = ("title", "author")
#     search_fields = ("title", "author")

# Terminal commands:
# python manage.py makemigrations
# python manage.py migrate
# python manage.py createsuperuser