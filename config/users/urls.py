from django.urls import path
from .views import api_root, create_user

urlpatterns = [
    path('', api_root),              
    path('users/', api_root),
    path('users/create/', create_user),
]