
from django.urls import path
from . import views

urlpatterns = [
    path('', views.TeamListView.as_view(), name='teams'),
    path('<str:sport_name>/', views.teams_by_sport, name='teams_by_sport'),
    path('<str:sport_name>/<str:team_name>/', views.store_by_team, name='store'),
]
