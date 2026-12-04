from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        response.data = {
            "success": False,
            "status_code": response.status_code,
            "errors": response.data,
        }
        return response

    # Unexpected server errors should not expose internal details.
    return Response(
        {
            "success": False,
            "errors": {
                "detail": "An unexpected server error occurred."
            },
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )


# Add to settings.py:
#
# REST_FRAMEWORK = {
#     "EXCEPTION_HANDLER":
#         "your_app_name.14_api_error_handling.custom_exception_handler",
# }
#
# Note: Python module names cannot contain hyphens, and a numeric
# filename prefix is not suitable for a normal dotted import.
# For actual project integration, place this function in a valid
# module such as api/exceptions.py and reference:
# "api.exceptions.custom_exception_handler"