# Register your models here.

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.models import Appointment
from .models import User, Doctor, Patient, Specialty


# Gestion des utilisateurs
#admin.site.register(User, UserAdmin)

@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations', {'fields': ('email','first_name', 'last_name')}),
    )

class AppointmentInline(admin.TabularInline):
    model = Appointment
    extra = 1


# Gestion des médecins
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    inlines = [AppointmentInline]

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

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)

        super().save_model(request, obj, form, change)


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
