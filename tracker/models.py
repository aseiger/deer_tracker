from django.db import models

# Create your models here.

class DeerSighting(models.Model):
    """Model to track deer sightings"""
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('U', 'Unknown'),
    ]
    
    location = models.CharField(max_length=200, help_text="Location of the sighting")
    date_time = models.DateTimeField(auto_now_add=True)
    description = models.TextField(help_text="Description of the deer and sighting")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='U')
    estimated_age = models.CharField(max_length=50, blank=True, help_text="Estimated age of the deer")
    notes = models.TextField(blank=True, help_text="Additional notes")
    ai_analysis = models.TextField(blank=True, help_text="AI-generated analysis from Ollama/Qwen3")
    
    class Meta:
        ordering = ['-date_time']
    
    def __str__(self):
        return f"Deer sighting at {self.location} on {self.date_time.strftime('%Y-%m-%d %H:%M')}"

