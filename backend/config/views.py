from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def health(request):
    """Liveness check for Render and for checks after each deploy.

    It does not touch the database on purpose: pinging it every few minutes
    must not keep Neon awake (that would use up the free compute hours).
    """
    return JsonResponse({"status": "ok", "version": settings.APP_VERSION})

