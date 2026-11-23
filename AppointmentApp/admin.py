# Register your models here.

from django.contrib import admin

from .models import Appointment


# Action pour confirmer plusieurs rendez-vous
@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirmer_rendez_vous(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


# Gestion des rendez-vous
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'reason',
        'status',
        'appointment_date',
        'duration_minutes',
        'doctor',
        'patient'
    )

    list_filter = ('status', 'appointment_date')

    search_fields = (
        'reason',
        'doctor__username',
        'patient__username'
    )

    list_editable = ('status',)

    ordering = ('appointment_date',)

    list_per_page = 10

    readonly_fields = ('created_at', 'updated_at')

    actions = [confirmer_rendez_vous]

    fieldsets = (
        ('Informations du rendez-vous', {
            'fields': ('reason', 'status', 'prescription')
        }),

        ('Date et durée', {
            'fields': ('appointment_date', 'duration_minutes')
        }),

        ('Médecin et patient', {
            'fields': ('doctor', 'patient')
        }),

        ('Dates de création et modification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
