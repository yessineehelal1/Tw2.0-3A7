from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError


# Create your models here.
class User(AbstractUser):
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"

    pass

def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")

class Doctor(User):

    license_number = models.CharField(max_length=6,unique=True,
                validators=[RegexValidator(
                    regex=r'^\d{6}$',
                    message="Le numéro de licence doit contenir exactement 6 chiffres."
            )])

    phone = models.CharField(max_length=8,
            validators=[
                RegexValidator(
                    regex=r'^\d{8}$',
                    message="Le numéro de téléphone doit contenir exactement 8 chiffres."
                )
            ])

    specialties = models.ManyToManyField('Specialty',related_name='doctors')

    class Meta:
        verbose_name = "Médecin"
        verbose_name_plural = "Médecins"

    def __str__(self):
        return f"{self.username} - Licence : {self.license_number}"

class Patient(User):
    national_id=models.CharField(max_length=8,unique=True,
                validators=[RegexValidator(regex=r'^\d{8}$',message="Le numéro d'identité doit contenir exactement 8 chiffres.")
                ])

    phone=models.CharField(max_length=8,
                validators=[RegexValidator(
                    regex=r'^\d{8}$',
                    message="Le numéro de téléphone doit contenir exactement 8 chiffres."
                )])

    birth_date = models.DateField(validators=[validate_past_date])

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.username} - Identifiant : {self.national_id}"


class Specialty(models.Model):
    name=models.CharField(max_length=255)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Spécialité",
        verbose_name_plural = "Spécialités"