from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


products = [
    {"id": 1, "name": "Laptop", "price": 85000},
    {"id": 2, "name": "Keyboard", "price": 2500},
]


@api_view(["GET", "POST"])
def product_list(request):
    if request.method == "GET":
        return Response(products, status=status.HTTP_200_OK)

    new_product = request.data.copy()
    new_product["id"] = max(
        (product["id"] for product in products),
        default=0,
    ) + 1

    products.append(new_product)

    return Response(new_product, status=status.HTTP_201_CREATED)