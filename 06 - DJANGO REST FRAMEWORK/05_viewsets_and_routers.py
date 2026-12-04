from rest_framework import serializers, viewsets, routers


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)


class ProductViewSet(viewsets.ViewSet):
    products = [
        {"id": 1, "name": "Laptop", "price": "85000.00"},
        {"id": 2, "name": "Mouse", "price": "1500.00"},
    ]

    def list(self, request):
        serializer = ProductSerializer(self.products, many=True)
        from rest_framework.response import Response
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        from rest_framework.response import Response
        from rest_framework import status

        product = next(
            (item for item in self.products if str(item["id"]) == str(pk)),
            None,
        )

        if product is None:
            return Response(
                {"detail": "Product not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(ProductSerializer(product).data)


router = routers.DefaultRouter()
router.register("products", ProductViewSet, basename="product")