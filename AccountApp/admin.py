# Register your models here.

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty


# Gestion des utilisateurs
admin.site.register(User, UserAdmin)


# Gestion des médecins
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'username',
        'first_name',
        'last_name',
        'license_number',
        'phone'
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'license_number'
    )

    list_filter = ('specialties',)
    ordering = ('last_name',)


# Gestion des patients
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        'national_id',
        'username',
        'first_name',
        'last_name',
        'phone',
        'birth_date'
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'national_id'
    )

    list_filter = ('birth_date',)
    ordering = ('last_name',)


# Gestion des spécialités
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):

    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)
