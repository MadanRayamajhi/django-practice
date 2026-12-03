# Django QuerySet and ORM Practice

# Run these examples inside a Django view, shell,
# or another context where Product is imported.
#
# from store.models import Product
#
# Get all products:
# products = Product.objects.all()
#
# Get one product:
# product = Product.objects.get(pk=1)
#
# Get the first product:
# product = Product.objects.first()
#
# Create a product:
# product = Product.objects.create(
#     name="Keyboard",
#     price=1500.00,
# )
#
# Update a product:
# Product.objects.filter(pk=1).update(price=1600.00)
#
# Delete products matching a condition:
# Product.objects.filter(stock=0).delete()
#
# Count products:
# count = Product.objects.count()

orm_operations = [
    "all()",
    "get()",
    "filter()",
    "exclude()",
    "create()",
    "update()",
    "delete()",
    "count()",
    "first()",
    "exists()",
]

for operation in orm_operations:
    print("QuerySet operation:", operation)