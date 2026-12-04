from rest_framework import serializers


class CategorySerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    category = CategorySerializer()


product_data = {
    "id": 1,
    "name": "Laptop",
    "price": "85000.00",
    "category": {
        "id": 1,
        "name": "Electronics",
    },
}


if __name__ == "__main__":
    serializer = ProductSerializer(data=product_data)

    if serializer.is_valid():
        print(serializer.validated_data)
    else:
        print(serializer.errors)