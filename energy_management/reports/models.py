from django.db import models

# Create your models here.
class Threshold(models.Model):
    threshold_id = models.AutoField(primary_key=True)
    location_id = models.IntegerField()  # Clé étrangère vers la table Locations
    threshold_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'Thresholds'  # Nom exact de la table MySQL

    def __str__(self):
        return f"Seuil: {self.threshold_value} pour {self.location_id}"

class Alert(models.Model):
    alert_id = models.AutoField(primary_key=True)
    threshold_id = models.IntegerField()  # Clé étrangère vers la table Thresholds
    alert_date = models.DateField(auto_now_add=True)
    alert_message = models.CharField(max_length=255)

    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'alerts'  # Nom exact de la table MySQL

    def __str__(self):
        return f"Alerte: {self.alert_message} le {self.alert_date}"