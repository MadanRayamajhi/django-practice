
cd C:\Users\dell\django-practice

$dir = "07 - ADVANCED DJANGO\01_middleware"
New-Item -ItemType Directory -Path $dir -Force | Out-Null

@'
import time


class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)

        elapsed = time.perf_counter() - start
        response["X-Request-Duration"] = f"{elapsed:.4f}s"

        return response
'@ | Set-Content "$dir\middleware.py" -Encoding utf8

git add -- "$dir/middleware.py"
git commit -m "Add custom Django request timing middleware"
git push origin main
