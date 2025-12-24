from django.db import models

class Equipment(models.Model):
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    last_maintenance = models.DateField()

    def __str__(self):
        return self.name
