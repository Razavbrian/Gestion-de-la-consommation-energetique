from rest_framework.routers import DefaultRouter
from .views import EnergyConsumptionViewSet
from django.urls import path
from .views import add_consumption


router = DefaultRouter()
router.register(r'', EnergyConsumptionViewSet)

urlpatterns = [
    path('add/', add_consumption, name='add_consumption'),
]