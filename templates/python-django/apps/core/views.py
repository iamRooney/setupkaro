# Create your views here.
from django.http import JsonResponse


def health_check(request):
    return JsonResponse(
        {
            "status": "healthy",
            "message": "Django application is running",
        }
    )
