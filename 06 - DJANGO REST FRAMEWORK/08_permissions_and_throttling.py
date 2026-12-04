from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView
from rest_framework.response import Response


class ProductRateThrottle(UserRateThrottle):
    scope = "products"


class ProtectedProductAPIView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProductRateThrottle]

    def get(self, request):
        return Response(
            {
                "message": "Access granted.",
                "user": request.user.username,
            }
        )