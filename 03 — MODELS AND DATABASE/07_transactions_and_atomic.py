# Django Database Transactions Practice

# from django.db import transaction
# from store.models import Product
#
# @transaction.atomic
# def reduce_stock(product_id, quantity):
#     product = Product.objects.select_for_update().get(
#         pk=product_id
#     )
#
#     if quantity <= 0:
#         raise ValueError("Quantity must be positive.")
#
#     if product.stock < quantity:
#         raise ValueError("Insufficient stock.")
#
#     product.stock -= quantity
#     product.save(update_fields=["stock"])
#
#     return product.stock
#
# If an exception escapes an atomic block, Django rolls back
# the transaction.
#
# select_for_update() locks selected rows on databases that
# support row-level locking. It must be used inside a transaction.

transaction_concepts = [
    "transaction.atomic()",
    "Commit",
    "Rollback",
    "select_for_update()",
    "Data consistency",
]

for concept in transaction_concepts:
    print("Transaction concept:", concept)