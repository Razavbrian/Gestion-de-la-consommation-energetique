from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer
import qrcode
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image
# Create your views here.
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def perform_create(self, serializer):
        employee = serializer.save()

        # Générer le QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(employee.id)
        qr.make(fit=True)

        img = qr.make_image(fill='black', back_color='white')
        img_buffer = BytesIO()
        img.save(img_buffer, format='PNG')

        # Sauvegarder l'image dans le modèle Employee
        employee.qr_code.save(f'{employee.name}_qrcode.png', ContentFile(img_buffer.getvalue()))