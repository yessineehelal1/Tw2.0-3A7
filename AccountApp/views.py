from django.http import HttpResponse, Http404
from django.shortcuts import render, get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django import forms

from django.contrib.auth.mixins import LoginRequiredMixin

from AccountApp.forms import InscriptionPatientForm
from AccountApp.models import Doctor, Patient
from AppointmentApp.models import Appointment
from AppointmentApp.forms import AppointmentForm


# Create your views here.
def home(req):
    return HttpResponse('Hello, world.')
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors':liste})
'''

class ListDoctorView(LoginRequiredMixin,ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'

def detailDoctor(req, id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor Does Not Exist")

    return render(req,'accounts/detail_doctor.html',{'doc':doctor,'liste':liste_app})

class AddDoctorView(LoginRequiredMixin,CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    context_object_name = 'doctors'
    success_url = reverse_lazy("listeDoctors")

    def get_form(self , form_class=None):
        form = super().get_form(form_class)
        form.fields['password'].widget=forms.PasswordInput()
        return form

class ListPatient(LoginRequiredMixin,ListView):
    model = Patient
    template_name='accounts/liste_patient.html'
    context_object_name='patients'

class MesRdvs(LoginRequiredMixin,ListView):
    #model = Appointment
    context_object_name = 'rendez_vous'
    template_name = 'accounts/RendezVousByPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient,pk=self.kwargs['user_id'])
        return (Appointment.objects.filter(patient=self.patient).select_related('doctor'))

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['patient']=self.patient
        return context

class UpdateRdvView(LoginRequiredMixin,UpdateView):
    model=Appointment
    form_class=AppointmentForm
    template_name='accounts/rdv_patient_form.html'

    def get_success_url(self):
        return reverse('listeRendezVous', kwargs={'user_id': self.object.patient_id})

class DeleteAppointement(LoginRequiredMixin,DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'

    def get_success_url(self):
        return reverse('listeRendezVous', kwargs={'user_id': self.object.patient_id})

class PatientCreationView(CreateView):
    model = Patient
    template_name = 'accounts/forms_patient.html'
    form_class = InscriptionPatientForm
    success_url = reverse_lazy("login")