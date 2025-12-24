from django.urls import path
from .views import inventory_list_create, inventory_detail

urlpatterns = [
    path('', inventory_list_create),
    path('<int:pk>/', inventory_detail),
]
