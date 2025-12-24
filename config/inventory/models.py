from django.db import models
from production.models import ProductionBatch

class Inventory(models.Model):
    batch = models.ForeignKey(ProductionBatch, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.batch.batch_no
