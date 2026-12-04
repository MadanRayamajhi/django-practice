from rest_framework.pagination import PageNumberPagination
from rest_framework.generics import ListAPIView
from rest_framework import serializers

# Replace this example serializer and queryset with your actual model.


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)


PRODUCTS = [
    {"id": number, "name": f"Product {number}"}
    for number in range(1, 51)
]


class ProductPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 50


class ProductListAPIView(ListAPIView):
    serializer_class = ProductSerializer
    pagination_class = ProductPagination

    def get_queryset(self):
        return PRODUCTS