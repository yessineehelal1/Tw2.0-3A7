from django.urls import path

from .views import home, detailDoctor, ListDoctorView, AddDoctorView

urlpatterns = [
    path('home/',home,name='homepage'),
    path('doctors/', ListDoctorView.as_view(), name='listeDoctors'),
    path('doctors/<int:id>',detailDoctor,name='detailDoctor'),
    path('doctors/create/',AddDoctorView.as_view(),name='addDoctor'),
]