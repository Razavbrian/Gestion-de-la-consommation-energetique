from rest_framework import viewsets
from .models import Alert
from .serializers import AlertSerializer
from django.shortcuts import render

# Create your views here.
class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    
def alerts_view(request):
    alerts = Alert.objects.all()
    return render(request, 'alerts.html', {'alerts': alerts})

def download_report(request):
    # Dummy data for demonstration
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="report.csv"'
    writer = csv.writer(response)
    writer.writerow(['User', 'Consumption', 'Date'])
    return response