from rest_framework import serializers
from .models import ProductionBatch

class ProductionBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductionBatch
        fields = '__all__'
