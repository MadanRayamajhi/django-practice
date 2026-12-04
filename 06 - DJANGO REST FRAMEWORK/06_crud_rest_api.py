from rest_framework import generics, serializers
from rest_framework.permissions import AllowAny


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)


# Replace Product with your actual Django model.
# Import Product from your application's models.py.
#
# Example:
# from store.models import Product
#
# class ProductListCreateAPIView(generics.ListCreateAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer
#     permission_classes = [AllowAny]
#
# For a ModelSerializer, define:
# class ProductSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Product
#         fields = "__all__"
#
# Add RetrieveUpdateDestroyAPIView for detail, update, and delete.