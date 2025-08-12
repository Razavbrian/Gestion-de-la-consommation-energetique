from rest_framework import viewsets
from .models import EnergyConsumption
from .serializers import EnergyConsumptionSerializer
from django.shortcuts import render, redirect
from .forms import EnergyConsumptionForm


# Create your views here.
class EnergyConsumptionViewSet(viewsets.ModelViewSet):
    queryset = EnergyConsumption.objects.all()
    serializer_class = EnergyConsumptionSerializer
    
def add_consumption(request):
    if request.method == 'POST':
        form = EnergyConsumptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = EnergyConsumptionForm()
    return render(request, 'add_consumption.html', {'form': form})
from django.shortcuts import render
from django.db.models import Sum
from .models import EnergyConsumption
from reports.models import Alert  # Importe les modèles nécessaires

def dashboard(request):
    # Récupérer la consommation du mois en cours (par exemple : septembre)
    current_month_consumption = EnergyConsumption.objects.filter(consumption_date__month=9).aggregate(Sum('consumption_value'))

    # Récupérer la consommation du mois précédent (par exemple : août)
    last_month_consumption = EnergyConsumption.objects.filter(consumption_date__month=8).aggregate(Sum('consumption_value'))

    # Récupérer les alertes disponibles
    alerts = Alert.objects.all()

    # Préparer les données pour les graphiques (labels et data)
    labels = ['January', 'February', 'March', 'April', 'May']  # Exemple de mois
    data = [120, 190, 300, 500, 200]  # Exemple de données de consommation

    # Contexte à envoyer au template
    context = {
        'current_month_consumption': current_month_consumption['consumption_value__sum'] or 0,  # Valeur par défaut 0 si aucune donnée
        'last_month_consumption': last_month_consumption['consumption_value__sum'] or 0,
        'alerts': alerts,
        'labels': labels,
        'data': data,
    }

    # Rendre le template avec les données
    return render(request, 'dashboard.html', context)
