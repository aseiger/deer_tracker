# Deer Tracker

A Django web application for tracking deer sightings with AI-powered analysis using Ollama and Qwen3.

## Features

- 📝 Record deer sightings with detailed information
- 🤖 AI-powered analysis using Ollama and Qwen3 model
- 📊 View all sightings with filtering capabilities
- 🎯 Individual sighting detail pages with AI insights
- ⚡ Real-time Ollama connection status monitoring
- 📱 Responsive web interface

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai) installed and running
- Qwen3 model pulled in Ollama

## Installation

1. Clone the repository:
```bash
git clone https://github.com/aseiger/deer_tracker.git
cd deer_tracker
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Run database migrations:
```bash
python manage.py migrate
```

4. (Optional) Create a superuser for admin access:
```bash
python manage.py createsuperuser
```

## Ollama Setup

1. Install Ollama from [https://ollama.ai](https://ollama.ai)

2. Pull the Qwen3 model:
```bash
ollama pull qwen3
```

3. Start Ollama (it runs on port 11434 by default):
```bash
ollama serve
```

## Running the Application

1. Start the Django development server:
```bash
python manage.py runserver
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

3. Check Ollama connection status at:
```
http://localhost:8000/ollama-status/
```

## Usage

### Recording a Sighting

1. Click "New Sighting" in the navigation menu
2. Fill in the sighting details:
   - Location (where you saw the deer)
   - Gender (Male/Female/Unknown)
   - Estimated Age (optional)
   - Description (describe what you observed)
   - Additional Notes (optional)
3. Click "Submit & Get AI Analysis"
4. The AI will automatically analyze your sighting and provide insights

### Viewing Sightings

- **Home Page**: Shows the 10 most recent sightings
- **All Sightings**: View a complete table of all recorded sightings
- **Detail View**: Click on any sighting to see full details and AI analysis

### Admin Interface

Access the Django admin at `http://localhost:8000/admin/` to manage sightings with advanced features.

## Configuration

The Ollama configuration can be modified in `deer_project/settings.py`:

```python
OLLAMA_HOST = 'http://localhost:11434'  # Ollama server URL
OLLAMA_MODEL = 'qwen3:latest'           # Model to use
```

## Project Structure

```
deer_tracker/
├── deer_project/          # Django project settings
│   ├── settings.py        # Main configuration
│   └── urls.py            # Root URL configuration
├── tracker/               # Main application
│   ├── models.py          # DeerSighting model
│   ├── views.py           # View functions
│   ├── forms.py           # DeerSightingForm
│   ├── ollama_service.py  # Ollama/AI integration
│   ├── urls.py            # App URL patterns
│   ├── admin.py           # Admin configuration
│   └── templates/         # HTML templates
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## Technologies Used

- **Django 4.2**: Web framework
- **Ollama**: Local AI model server
- **Qwen3**: Large language model for analysis
- **SQLite**: Database (default)
- **Python 3.12**: Programming language

## Troubleshooting

### Ollama Connection Issues

If you see "Ollama connection failed" errors:

1. Ensure Ollama is running: `ollama serve`
2. Verify the Qwen3 model is installed: `ollama list`
3. Check the Ollama host configuration in settings.py
4. Visit the `/ollama-status/` page to diagnose the issue

### Model Not Found

If Qwen3 is not found:
```bash
ollama pull qwen3
```

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
