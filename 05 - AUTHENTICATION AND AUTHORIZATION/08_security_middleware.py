from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin


class AuthenticationAuditMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.path.startswith("/private/"):
            if not request.user.is_authenticated:
                return HttpResponse(
                    "Authentication required.",
                    status=401,
                )

        return None