# consumption/forms.py

from django import forms
from .models import EnergyConsumption

class EnergyConsumptionForm(forms.ModelForm):
    class Meta:
        model = EnergyConsumption
        fields = ['user_id', 'location_id', 'consumption_date', 'consumption_value']
