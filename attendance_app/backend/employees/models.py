from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    qr_code = models.ImageField(upload_to='qrcodes/')

    def __str__(self):
        return self.name