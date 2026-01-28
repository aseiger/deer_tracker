from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from .models import DeerSighting
from .forms import DeerSightingForm
from .ollama_service import OllamaService


def index(request):
    """Home page showing recent deer sightings"""
    sightings = DeerSighting.objects.all()[:10]
    return render(request, 'tracker/index.html', {'sightings': sightings})


def sighting_list(request):
    """List all deer sightings"""
    sightings = DeerSighting.objects.all()
    return render(request, 'tracker/sighting_list.html', {'sightings': sightings})


def sighting_detail(request, pk):
    """Detail view for a specific deer sighting"""
    sighting = get_object_or_404(DeerSighting, pk=pk)
    return render(request, 'tracker/sighting_detail.html', {'sighting': sighting})


def sighting_create(request):
    """Create a new deer sighting with AI analysis"""
    if request.method == 'POST':
        form = DeerSightingForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                sighting = form.save(commit=False)
                
                # Get AI analysis using Ollama/Qwen3
                ollama_service = OllamaService()
                sighting.ai_analysis = ollama_service.analyze_sighting(
                    location=sighting.location,
                    description=sighting.description,
                    gender=sighting.get_gender_display(),
                    estimated_age=sighting.estimated_age,
                    notes=sighting.notes
                )
                
                sighting.save()
                messages.success(request, 'Deer sighting recorded successfully with AI analysis!')
            return redirect('sighting_detail', pk=sighting.pk)
    else:
        form = DeerSightingForm()
    
    return render(request, 'tracker/sighting_form.html', {'form': form, 'title': 'New Sighting'})


def check_ollama(request):
    """Check Ollama connection status"""
    ollama_service = OllamaService()
    is_connected, message = ollama_service.check_connection()
    
    return render(request, 'tracker/ollama_status.html', {
        'is_connected': is_connected,
        'message': message
    })

