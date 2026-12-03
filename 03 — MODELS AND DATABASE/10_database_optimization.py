# Django Database Optimization Practice

# from django.db.models import Prefetch
# from store.models import Product
#
# Select related objects using SQL JOIN:
# products = Product.objects.select_related("category")
#
# Prefetch related collections using separate queries:
# categories = Category.objects.prefetch_related("products")
#
# Retrieve only needed fields:
# products = Product.objects.only("id", "name", "price")
#
# Retrieve values instead of full model objects:
# products = Product.objects.values("name", "price")
#
# Check whether records exist:
# has_products = Product.objects.exists()
#
# Count records in the database:
# product_count = Product.objects.count()
#
# Inspect the query plan:
# print(Product.objects.filter(is_active=True).explain())
#
# Measure query counts and execution time before optimizing.
# Add indexes based on actual query patterns.

optimization_techniques = [
    "select_related()",
    "prefetch_related()",
    "only()",
    "defer()",
    "values()",
    "exists()",
    "QuerySet.explain()",
    "Database indexes",
    "Query count measurement",
]

for technique in optimization_techniques:
    print("Optimization technique:", technique)