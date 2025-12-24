from django.urls import path
from .views import production_batches, create_batch

urlpatterns = [
    path('', production_batches, name='production-list'),
    path('create/', create_batch, name='production-create'),
]
