from django.shortcuts import render


def home(request):
    """Render the FitnessMaster landing page."""
    return render(request, 'home.html')
