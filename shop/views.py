from django.shortcuts import render
from .models import Sport

def home(request):
    sports = Sport.objects.all()
    return render(request, 'home.html', {'sports': sports})
