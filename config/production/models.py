from django.db import models
from raw_materials.models import RawMaterial

class ProductionBatch(models.Model):
    batch_no = models.CharField(max_length=50)
    raw_material = models.ForeignKey(RawMaterial, on_delete=models.CASCADE)
    process_parameters = models.JSONField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.batch_no
