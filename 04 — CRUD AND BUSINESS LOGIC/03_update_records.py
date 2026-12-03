# Django Update Records Practice

# from store.models import Product
#
# Update one record:
# product = Product.objects.get(pk=1)
# product.price = 1800.00
# product.save(update_fields=["price"])
#
# Update matching records:
# Product.objects.filter(is_active=False).update(
#     is_active=True
# )
#
# Update multiple fields:
# product = Product.objects.get(pk=1)
# product.name = "Mechanical Keyboard"
# product.price = 2500.00
# product.save(update_fields=["name", "price"])
#
# Important:
# QuerySet.update() executes a direct SQL update.
# It does not call each model instance's save() method
# or send normal pre_save/post_save signals.

update_methods = [
    "Retrieve an object and modify its fields",
    "Save changes with save()",
    "Use QuerySet.update() for bulk updates",
    "Use update_fields when appropriate",
]

for method in update_methods:
    print("Update practice:", method)