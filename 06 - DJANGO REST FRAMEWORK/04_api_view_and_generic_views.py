from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import serializers


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)


PRODUCTS = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Mouse"},
]


class ProductAPIView(APIView):
    def get(self, request):
        return Response(PRODUCTS)


class ProductListView(ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return PRODUCTS

    def list(self, request, *args, **kwargs):
        serializer = self.get_serializer(
            self.get_queryset(),
            many=True,
        )
        return Response(serializer.data)