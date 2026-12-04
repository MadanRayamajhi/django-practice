from rest_framework.views import APIView
from rest_framework.response import Response


class ProductAPIView(APIView):
    def get(self, request, *args, **kwargs):
        version = request.version

        if version == "v1":
            return Response({
                "version": "v1",
                "message": "Product API version 1",
            })

        if version == "v2":
            return Response({
                "version": "v2",
                "message": "Product API version 2",
                "features": ["search", "filtering"],
            })

        return Response({
            "message": "Unsupported API version",
        })


# Add to settings.py:
#
# REST_FRAMEWORK = {
#     "DEFAULT_VERSIONING_CLASS":
#         "rest_framework.versioning.URLPathVersioning",
#     "DEFAULT_VERSION": "v1",
#     "ALLOWED_VERSIONS": ["v1", "v2"],
# }
#
# Add to urls.py:
#
# path(
#     "api/<str:version>/products/",
#     ProductAPIView.as_view(),
#     name="versioned-products",
# )