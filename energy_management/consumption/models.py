from django.db import models
from users.models import User

# Create your models here.
class Location(models.Model):
    location_id = models.AutoField(primary_key=True)
    location_name = models.CharField(max_length=255)

    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'locations'  # Nom exact de la table MySQL

    def __str__(self):
        return self.location_name

class EnergyConsumption(models.Model):
    consumption_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()  # Lié à la table Users via une clé étrangère
    location_id = models.IntegerField()  # Lié à la table Locations via une clé étrangère
    consumption_date = models.DateField()
    consumption_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'energyconsumption'  # Nom exact de la table MySQL

    def __str__(self):
        return f"Consommation: {self.consumption_value} à {self.location_id} le {self.consumption_date}"