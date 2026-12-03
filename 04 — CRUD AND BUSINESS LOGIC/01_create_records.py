# Django Create Records Practice

# Run these examples in Django shell or application code.
#
# from store.models import Product
#
# Create one record:
# product = Product.objects.create(
#     name="Keyboard",
#     price=1500.00,
#     stock=10,
# )
#
# Create and save a record separately:
# product = Product(
#     name="Mouse",
#     price=800.00,
#     stock=20,
# )
# product.save()
#
# Create multiple records:
# Product.objects.bulk_create([
#     Product(name="Monitor", price=15000, stock=5),
#     Product(name="Headphones", price=2500, stock=12),
# ])
#
# Note: bulk_create() may bypass model save() methods and signals.

create_methods = [
    "Model.objects.create()",
    "Model() followed by save()",
    "Model.objects.bulk_create()",
]

for method in create_methods:
    print("Record creation method:", method)