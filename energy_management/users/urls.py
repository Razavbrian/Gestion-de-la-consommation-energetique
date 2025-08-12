from rest_framework.routers import DefaultRouter
from .views import UserViewSet
from .views import manage_users
from .views import CustomLoginView
from django.urls import path


router = DefaultRouter()
router.register(r'', UserViewSet)

urlpatterns = [
    path('manage/', manage_users, name='manage_users'),
    path('login/', CustomLoginView.as_view(), name='login'),
]