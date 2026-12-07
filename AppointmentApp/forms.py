from django import forms

from AppointmentApp.models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason']
        labels = {
            'appointment_date': 'Date du RDV',
            'reason' : 'Raison/Motif'
        }
        widgets = {
            'appointment_date' : forms.DateInput(
                attrs={'type' : 'date'},
                format='%Y-%m-%dT%H:%M',
            ),
            'reason' : forms.Textarea(attrs={"rows":3})
        }
