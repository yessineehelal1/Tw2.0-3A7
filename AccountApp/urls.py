from django.urls import path

from .views import home, detailDoctor, ListDoctorView, AddDoctorView, ListPatient, MesRdvs, UpdateRdvView, \
    DeleteAppointement, PatientCreationView

from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/',home,name='homepage'),
    path('doctors/', ListDoctorView.as_view(), name='listeDoctors'),
    path('doctors/<int:id>',detailDoctor,name='detailDoctor'),
    path('doctors/create/',AddDoctorView.as_view(),name='addDoctor'),
    path('patients/',ListPatient.as_view(), name='listePatients'),
    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(), name='listeRendezVous'),
    path('patients/<int:pk>/rendezvous/update', UpdateRdvView.as_view(), name='updateRDVPatient'),
    path('patients/<int:pk>/rendezvous/delete', DeleteAppointement.as_view(), name='deleteRDVPatient'),
    path('login/',LoginView.as_view(
        template_name='accounts/login_form.html'
    ), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('patients/register',PatientCreationView.as_view(), name='registerPatient'),
]