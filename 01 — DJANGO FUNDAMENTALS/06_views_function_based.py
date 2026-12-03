from django.http import HttpResponse, JsonResponse

def home(request):
    return HttpResponse("Welcome to the homepage!")

def about(request):
    return HttpResponse("About page")

def profile(request):
    return JsonResponse({
        "name": "Madan",
        "role": "Django Learner",
    })