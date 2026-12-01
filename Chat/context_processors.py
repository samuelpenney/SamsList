from django.conf import settings


def firebase_config(request):
    """Make the Firebase web API key available to every template."""
    return {"firebase_api_key": settings.CHAT_FIREBASE_API_KEY}
