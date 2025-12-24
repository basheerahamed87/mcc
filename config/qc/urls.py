from django.urls import path
from .views import qc_reports, create_qc_report

urlpatterns = [
    path('', qc_reports, name='qc-list'),
    path('create/', create_qc_report, name='qc-create'),
]
