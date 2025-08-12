from rest_framework import viewsets
from .models import User
from .serializers import UserSerializer
from django.shortcuts import render
from django.contrib.auth.views import LoginView
from .forms import CustomLoginForm

# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
class CustomLoginView(LoginView):
    template_name = 'login.html'  # Utiliser le template personnalisé
    authentication_form = CustomLoginForm  # Utiliser le formulaire personnalisé
    redirect_authenticated_user = True  # Rediriger si l'utilisateur est déjà connecté
        
def manage_users(request):
    users = User.objects.all()
    return render(request, 'user_management.html', {'users': users})