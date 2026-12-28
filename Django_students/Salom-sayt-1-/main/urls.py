
from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('student/create/', students_create, name='student_create'),
    path('plane/', plane, name='plane'),
    path('phone/', phone, name='phone'),
    path('profile/<str:username>/', profile, name='profile'),
    path('edit/<int:id>/', edit, name='edit'),
    path('test/', test, name='test'),
    path('about/', about, name='about'),
]
