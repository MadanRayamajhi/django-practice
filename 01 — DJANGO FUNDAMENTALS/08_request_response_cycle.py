from django.http import JsonResponse

def request_info(request):
    return JsonResponse({
        "method": request.method,
        "path": request.path,
        "authenticated": request.user.is_authenticated,
    })