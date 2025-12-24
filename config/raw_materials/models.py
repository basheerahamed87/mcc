from django.db import models

class RawMaterial(models.Model):
    name = models.CharField(max_length=100)
    supplier = models.CharField(max_length=100)
    batch_no = models.CharField(max_length=50)
    properties = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
