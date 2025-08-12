# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Alerts(models.Model):
    alert_id = models.AutoField(primary_key=True)
    threshold = models.ForeignKey('Thresholds', models.DO_NOTHING, blank=True, null=True)
    alert_date = models.DateField(blank=True, null=True)
    alert_message = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'alerts'


class Analysismetrics(models.Model):
    metric_id = models.AutoField(primary_key=True)
    location = models.ForeignKey('Locations', models.DO_NOTHING, blank=True, null=True)
    metric_name = models.CharField(max_length=255)
    metric_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'analysismetrics'


class Energyconsumption(models.Model):
    consumption_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('Users', models.DO_NOTHING, blank=True, null=True)
    location = models.ForeignKey('Locations', models.DO_NOTHING, blank=True, null=True)
    consumption_date = models.DateField()
    consumption_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'energyconsumption'


class Locations(models.Model):
    location_id = models.AutoField(primary_key=True)
    location_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'locations'


class Roles(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = 'roles'


class Thresholds(models.Model):
    threshold_id = models.AutoField(primary_key=True)
    location = models.ForeignKey(Locations, models.DO_NOTHING, blank=True, null=True)
    threshold_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'thresholds'


class Users(models.Model):
    user_id = models.AutoField(primary_key=True)
    email = models.CharField(unique=True, max_length=255)
    username = models.CharField(unique=True, max_length=255)
    password = models.CharField(max_length=255)
    role = models.ForeignKey(Roles, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users'
