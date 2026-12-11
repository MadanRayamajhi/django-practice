from decimal import Decimal
from django.db import transaction


@transaction.atomic
def transfer_balance(source, destination, amount):
    amount = Decimal(str(amount))

    if amount <= 0:
        raise ValueError("Transfer amount must be positive.")

    if source.pk == destination.pk:
        raise ValueError("Source and destination must be different.")

    if source.balance < amount:
        raise ValueError("Insufficient balance.")

    source.balance -= amount
    destination.balance += amount

    source.save(update_fields=["balance"])
    destination.save(update_fields=["balance"])

    return True