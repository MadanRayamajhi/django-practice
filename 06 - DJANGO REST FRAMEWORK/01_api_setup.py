from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(["GET"])
def api_home(request):
    return Response(
        {
            "message": "Welcome to the Django REST Framework API",
            "status": "success",
        },
        status=status.HTTP_200_OK,
    )