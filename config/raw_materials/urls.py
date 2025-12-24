from django.urls import path
from .views import *

urlpatterns=[
    path("rm/",raw_materials_list),
    path("sm/",add_raw_material),
]