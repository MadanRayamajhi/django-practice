$dir = "07 — ADVANCED DJANGO\01_middleware"
New-Item -ItemType Directory -Path $dir -Force | Out-Null
@'
import time


class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()
        response = self.get_response(request)
        duration = time.perf_counter() - start_time
        response["X-Request-Duration"] = f"{duration:.4f}s"
        return response
'@ | Set-Content "$dir\middleware.py" -Encoding utf8