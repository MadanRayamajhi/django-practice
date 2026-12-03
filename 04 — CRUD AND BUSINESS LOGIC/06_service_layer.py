# Django Service Layer Practice

# services.py
#
# from decimal import Decimal
# from django.db import transaction
# from store.models import Product
#
# @transaction.atomic
# def create_product(*, name, price, stock):
#     if not name.strip():
#         raise ValueError("Product name is required.")
#
#     if Decimal(price) < 0:
#         raise ValueError("Price cannot be negative.")
#
#     if stock < 0:
#         raise ValueError("Stock cannot be negative.")
#
#     return Product.objects.create(
#         name=name.strip(),
#         price=price,
#         stock=stock,
#     )
#
# views.py
#
# from django.shortcuts import redirect, render
# from .services import create_product
#
# A view can validate the request and call the service.
# Keep reusable business rules in services when appropriate.
#
# Never trust client-submitted values without validation.

service_responsibilities = [
    "Business rule validation",
    "Creating and updating records",
    "Coordinating multiple model operations",
    "Managing transaction boundaries",
    "Keeping views focused on HTTP requests and responses",
]

for responsibility in service_responsibilities:
    print("Service layer:", responsibility)