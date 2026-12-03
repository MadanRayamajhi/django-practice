# Django Signals and Model Methods Practice

# models.py
#
# from django.db import models
#
# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#
#     def __str__(self):
#         return self.name
#
#     def formatted_price(self):
#         return f"Rs. {self.price:.2f}"
#
#
# signals.py
#
# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from .models import Product
#
# @receiver(post_save, sender=Product)
# def product_saved(sender, instance, created, **kwargs):
#     if created:
#         print(f"Product created: {instance.name}")
#     else:
#         print(f"Product updated: {instance.name}")
#
#
# apps.py
#
# from django.apps import AppConfig
#
# class StoreConfig(AppConfig):
#     default_auto_field = "django.db.models.BigAutoField"
#     name = "store"
#
#     def ready(self):
#         from . import signals
#
# Signals should be used carefully. For complex business
# workflows, an explicit service may be easier to maintain.

model_method_examples = [
    "__str__()",
    "formatted_price()",
    "pre_save signal",
    "post_save signal",
    "pre_delete signal",
    "post_delete signal",
]

for example in model_method_examples:
    print("Model method or signal:", example)