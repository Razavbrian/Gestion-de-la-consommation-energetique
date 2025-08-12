from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=255)

    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'roles'  # Nom exact de la table MySQL

    def __str__(self):
        return self.role_name



class User(AbstractUser):
    user_id = models.AutoField(primary_key=True)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    
    REQUIRED_FIELDS = ['email', 'password'] 
    class Meta:
        managed = False  # Django ne gère pas cette table
        db_table = 'users'  # Nom exact de la table MySQL

    def __str__(self):
        return self.username