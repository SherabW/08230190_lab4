from django.shortcuts import render
from .models import LearningJourney

def index(request):
    journeys = LearningJourney.objects.all().order_by('-date')  # fixed typo and field name
    return render(request, 'index.html', {'journeys': journeys})  # fixed variable name

def about(request):
    return render(request, 'aboutMe.html')
