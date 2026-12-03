from django.http import HttpResponse
from django.views import View

class HomeView(View):
    def get(self, request):
        return HttpResponse("Welcome to Django!")

class AboutView(View):
    def get(self, request):
        return HttpResponse("About Django")