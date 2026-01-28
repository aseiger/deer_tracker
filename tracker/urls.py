from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sightings/', views.sighting_list, name='sighting_list'),
    path('sightings/<int:pk>/', views.sighting_detail, name='sighting_detail'),
    path('sightings/new/', views.sighting_create, name='sighting_create'),
    path('ollama-status/', views.check_ollama, name='ollama_status'),
]
