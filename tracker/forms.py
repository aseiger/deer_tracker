from django import forms
from .models import DeerSighting


class DeerSightingForm(forms.ModelForm):
    """Form for creating and editing deer sightings"""
    
    class Meta:
        model = DeerSighting
        fields = ['location', 'description', 'gender', 'estimated_age', 'notes']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe the deer and the sighting...'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any additional observations...'}),
            'location': forms.TextInput(attrs={'placeholder': 'e.g., North Woods, Trail 5'}),
            'estimated_age': forms.TextInput(attrs={'placeholder': 'e.g., Young adult, 2-3 years'}),
        }
