# Django Custom Managers and QuerySets Practice

# models.py
#
# from django.db import models
#
# class ProductQuerySet(models.QuerySet):
#     def active(self):
#         return self.filter(is_active=True)
#
#     def in_stock(self):
#         return self.filter(stock__gt=0)
#
# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     stock = models.PositiveIntegerField(default=0)
#     is_active = models.BooleanField(default=True)
#
#     objects = ProductQuerySet.as_manager()
#
# Usage:
#
# Product.objects.active()
# Product.objects.in_stock()
# Product.objects.active().in_stock()
#
# Custom QuerySets let you reuse common database filters.

manager_examples = [
    "Product.objects.active()",
    "Product.objects.in_stock()",
    "Product.objects.active().in_stock()",
]

for example in manager_examples:
    print("Custom QuerySet example:", example)