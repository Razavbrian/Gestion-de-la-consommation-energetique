from rest_framework import serializers
from .models import EnergyConsumption, Location

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ['location_id', 'location_name']

class EnergyConsumptionSerializer(serializers.ModelSerializer):
    location = LocationSerializer()

    class Meta:
        model = EnergyConsumption
        fields = ['consumption_id', 'user_id', 'location', 'consumption_date', 'consumption_value']
