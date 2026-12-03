# Django Read and List Records Practice

# from store.models import Product
#
# Get all records:
# products = Product.objects.all()
#
# Get one record:
# product = Product.objects.get(pk=1)
#
# Get the first record:
# product = Product.objects.first()
#
# Filter records:
# products = Product.objects.filter(is_active=True)
#
# Check whether records exist:
# has_products = Product.objects.filter(
#     is_active=True
# ).exists()
#
# Retrieve selected fields:
# products = Product.objects.values("name", "price")
#
# Safely handle a missing record:
# from django.shortcuts import get_object_or_404
# product = get_object_or_404(Product, pk=1)

read_methods = [
    "all()",
    "get()",
    "first()",
    "filter()",
    "exists()",
    "values()",
    "get_object_or_404()",
]

for method in read_methods:
    print("Read operation:", method)