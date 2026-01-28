"""
Ollama service for AI-powered deer tracking analysis using Qwen3
"""
import ollama
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


class OllamaService:
    """Service class for interacting with Ollama and Qwen3 model"""
    
    def __init__(self, host=None, model=None, timeout=30):
        self.host = host or getattr(settings, 'OLLAMA_HOST', 'http://localhost:11434')
        self.model = model or getattr(settings, 'OLLAMA_MODEL', 'qwen3:latest')
        self.timeout = timeout
        self.client = ollama.Client(host=self.host, timeout=self.timeout)
    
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
            str: AI-generated analysis, or an error message if analysis fails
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
            logger.error(f"Ollama analysis failed: {str(e)}")
            return "AI analysis is currently unavailable. Please ensure Ollama is running and the Qwen3 model is installed."
    
    def check_connection(self):
        """
        Check if Ollama is available and the model is accessible
        
        Returns:
            tuple: (bool: is_connected, str: status_message)
        """
        try:
            models = self.client.list()
            model_names = [m['name'] for m in models.get('models', [])]
            return True, f"Connected. Available models: {', '.join(model_names)}"
        except Exception as e:
            logger.warning(f"Ollama connection check failed: {str(e)}")
            return False, "Unable to connect to Ollama. Please check that Ollama is installed and running."
