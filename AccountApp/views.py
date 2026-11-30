from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from AccountApp.models import Doctor


# Create your views here.
def home(req):
    return HttpResponse('Hello, world. You\'re at the polls home page.')
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors':liste})
'''

class ListDoctorView(ListView):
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

class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    context_object_name = 'doctors'
    success_url = reverse_lazy("listDoctor")