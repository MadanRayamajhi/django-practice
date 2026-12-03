# Django Aggregation and Annotation Practice

# from django.db.models import Avg, Count, Max, Min, Sum, F
# from store.models import Product, Category
#
# Aggregate the entire queryset:
# summary = Product.objects.aggregate(
#     total_products=Count("id"),
#     average_price=Avg("price"),
#     highest_price=Max("price"),
#     lowest_price=Min("price"),
# )
#
# Sum product stock:
# total_stock = Product.objects.aggregate(
#     stock_total=Sum("stock")
# )
#
# Annotate each category with its product count:
# categories = Category.objects.annotate(
#     product_count=Count("products")
# )
#
# Calculate a value for each product:
# products = Product.objects.annotate(
#     stock_value=F("price") * F("stock")
# )

aggregation_examples = [
    "Count: counts records",
    "Sum: calculates a total",
    "Avg: calculates an average",
    "Max: finds the maximum",
    "Min: finds the minimum",
    "annotate(): adds calculated values to each result",
    "aggregate(): returns summary values",
]

for example in aggregation_examples:
    print(example)