from rest_framework.routers import DefaultRouter
from .views import AlertViewSet, alerts_view, download_report
from django.urls import path


router = DefaultRouter()
router.register(r'', AlertViewSet)

urlpatterns = [
    path('alerts/', alerts_view, name='alerts_view'),
    path('download/', download_report, name='download_report'),
]