# Django Pagination and Search Practice

# views.py
#
# from django.core.paginator import Paginator
# from django.shortcuts import render
# from .models import Product
#
# def product_list(request):
#     query = request.GET.get("q", "").strip()
#     products = Product.objects.filter(is_active=True)
#
#     if query:
#         products = products.filter(name__icontains=query)
#
#     paginator = Paginator(products, 8)
#     page_number = request.GET.get("page")
#     page_obj = paginator.get_page(page_number)
#
#     return render(
#         request,
#         "store/product_list.html",
#         {
#             "page_obj": page_obj,
#             "query": query,
#         },
#     )

products = [
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Headphones",
]

search_query = "mouse"

results = [
    product
    for product in products
    if search_query.lower() in product.lower()
]

print("Search query:", search_query)
print("Search results:", results)

items_per_page = 2
total_pages = (len(products) + items_per_page - 1) // items_per_page

print("Total products:", len(products))
print("Items per page:", items_per_page)
print("Total pages:", total_pages)