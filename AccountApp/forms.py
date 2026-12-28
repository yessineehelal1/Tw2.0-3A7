from django import forms
from django.contrib.auth.forms import UserCreationForm

from AccountApp.models import Patient


class InscriptionPatientForm(UserCreationForm):
    class Meta(UserCreationForm):
        model = Patient
        fields=('username','first_name','last_name','email','national_id','phone','birth_date')
        labels={
            'national_id':'Identifiant national',
            'first_name':'Prénom',
            'last_name':'Nom',
            'email':'Email',
        }

        widgets={
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
