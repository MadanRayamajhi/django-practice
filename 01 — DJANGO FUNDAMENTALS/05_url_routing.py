from django.urls import path
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Django!")

def about(request):
    return HttpResponse("About Page")

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
]