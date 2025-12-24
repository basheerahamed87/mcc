from django.urls import path
from .views import equipment_list, add_equipment

urlpatterns = [
    path('', equipment_list),
    path('create/', add_equipment),
]
