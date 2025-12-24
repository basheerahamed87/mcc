from django.db import models
from production.models import ProductionBatch

class QCReport(models.Model):
    STATUS_CHOICES = [
        ('PASS', 'Pass'),
        ('FAIL', 'Fail'),
    ]

    batch = models.ForeignKey(ProductionBatch, on_delete=models.CASCADE)
    predicted_quality = models.FloatField()
    actual_quality = models.FloatField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
