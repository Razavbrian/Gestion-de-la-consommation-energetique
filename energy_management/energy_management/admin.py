from django.contrib import admin
from energy_management.models import User, Role, Location, EnergyConsumption, Threshold, Alert
admin.site.register(User) 
admin.site.register(Role)
admin.site.register(Location) 
admin.site.register(EnergyConsumption)
admin.site.register(Threshold) 
admin.site.register(Alert)