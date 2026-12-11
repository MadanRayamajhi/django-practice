from django.db import transaction

from store.models import Product


@transaction.atomic
def update_product_stock(product_id, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    product = Product.objects.select_for_update().get(pk=product_id)

    if product.stock < quantity:
        raise ValueError("Insufficient stock.")

    product.stock -= quantity
    product.save(update_fields=["stock"])

    return product.stock