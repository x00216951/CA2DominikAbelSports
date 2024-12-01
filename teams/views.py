
from django.shortcuts import render, get_object_or_404
from .models import Sport, Team
from store.models import Product
from django.views.generic import ListView

def teams_by_sport(request, sport_name):
    sport_name_lower = sport_name.lower()  
    sport = get_object_or_404(Sport, name__iexact=sport_name_lower)  
    teams = sport.teams.all()
    return render(request, 'teams/teams_by_sport.html', {'sport': sport, 'teams': teams})

def store_by_team(request, sport_name , team_name):
    team = get_object_or_404(Team, name=team_name)
    products = Product.objects.filter(team=team)  
    return render(request, 'store/store.html', {'team': team, 'products': products})

class TeamListView(ListView):
    model = Team
    template_name = 'teams/teams_by_sport.html'
    context_object_name = 'teams'