
from rest_framework import viewsets

from AccountApp.models import Specialty
from AccountApp.serializers import SpecialitySerializer, AppointmentSerializer
from AppointmentApp.models import Appointment


class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialitySerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer