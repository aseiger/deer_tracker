"""
Ollama service for AI-powered deer tracking analysis using Qwen3
"""
import ollama
from django.conf import settings


class OllamaService:
    """Service class for interacting with Ollama and Qwen3 model"""
    
    def __init__(self, host=None, model=None):
        self.host = host or getattr(settings, 'OLLAMA_HOST', 'http://localhost:11434')
        self.model = model or getattr(settings, 'OLLAMA_MODEL', 'qwen3:latest')
        self.client = ollama.Client(host=self.host)
    
    def analyze_sighting(self, location, description, gender, estimated_age, notes):
        """
        Analyze a deer sighting using Ollama/Qwen3
        
        Args:
            location: Location of the sighting
            description: Description of the deer
            gender: Gender of the deer
            estimated_age: Estimated age
            notes: Additional notes
            
        Returns:
            str: AI-generated analysis
        """
        prompt = f"""You are a wildlife expert analyzing a deer sighting. Based on the following information, provide a brief analysis:

Location: {location}
Description: {description}
Gender: {gender}
Estimated Age: {estimated_age}
Notes: {notes}

Please provide:
1. Identification insights (species, characteristics)
2. Behavioral observations
3. Recommendations for tracking
4. Any concerns or notable patterns

Keep the analysis concise and informative."""

        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        'role': 'user',
                        'content': prompt,
                    },
                ]
            )
            return response['message']['content']
        except Exception as e:
            return f"Error analyzing sighting: {str(e)}"
    
    def check_connection(self):
        """Check if Ollama is available and the model is accessible"""
        try:
            models = self.client.list()
            model_names = [m['name'] for m in models.get('models', [])]
            return True, f"Connected. Available models: {', '.join(model_names)}"
        except Exception as e:
            return False, f"Connection failed: {str(e)}"
