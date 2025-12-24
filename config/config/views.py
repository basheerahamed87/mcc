from django.http import HttpResponse

def home(request):
    return HttpResponse("Django Backend is Running Successfully")
