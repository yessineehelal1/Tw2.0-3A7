from rest_framework import serializers

from AccountApp.models import Specialty
from AppointmentApp.models import Appointment


class SpecialitySerializer(serializers.ModelSerializer):
    class Meta:
        model=Specialty
        fields='__all__'
        read_only_fields=('created_at','updated_at',)

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Appointment
        fields='__all__'
        read_only_fields=('created_at','updated_at',)