# Django Filtering and Ordering Practice

# from store.models import Product
#
# Exact match:
# products = Product.objects.filter(is_active=True)
#
# Case-insensitive search:
# products = Product.objects.filter(name__icontains="phone")
#
# Greater than:
# products = Product.objects.filter(price__gt=1000)
#
# Range:
# products = Product.objects.filter(
#     price__range=(500, 5000)
# )
#
# Exclude products:
# products = Product.objects.exclude(stock=0)
#
# Ascending order:
# products = Product.objects.order_by("price")
#
# Descending order:
# products = Product.objects.order_by("-price")
#
# Multiple ordering fields:
# products = Product.objects.order_by("category_id", "-price")

filter_lookups = [
    "exact",
    "icontains",
    "contains",
    "gt",
    "gte",
    "lt",
    "lte",
    "range",
    "in",
    "isnull",
]

for lookup in filter_lookups:
    print("Django lookup:", lookup)