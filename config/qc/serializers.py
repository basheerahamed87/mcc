from rest_framework import serializers
from .models import QCReport

class QCReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = QCReport
        fields = '__all__'
