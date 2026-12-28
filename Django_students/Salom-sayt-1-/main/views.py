# from django.db.models.base import ModelBase
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student

def home(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'home.html', {'students': students})


def students_create(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age')
        )
        return redirect('home')

    return render(request, 'students_create.html')



def plane(request):
    return render(request, 'plane.html')

def phone(request):
    return render(request, 'phone.html')

def profile(request, username):
    return HttpResponse(f'Bu profil egasi: {username}')

def edit(request, id):
    return HttpResponse(f'Edit profil egasi: {id}')

def test(request):
    context = {
        'name': 'Ali',
        'age': 20,
        'skills': ['python', 'java', 'ruby'],
    }
    return render(request, 'test.html', context)

def about(request):
    context = {
        'name': 'Vali',
        'age': 24,
        'skills': ['Speaking: 8.5', 'Football', 'Run: sec 42km/h'],
    }
    return render(request, 'About.html', context)