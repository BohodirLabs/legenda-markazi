from django.conf import settings
from django.http import Http404, JsonResponse
from django.views.decorators.http import require_GET
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.settings import api_settings
from rest_framework.throttling import AnonRateThrottle


@require_GET
def health(request):
    """Liveness check for Render and for checks after each deploy.

    It does not touch the database on purpose: pinging it every few minutes
    must not keep Neon awake (that would use up the free compute hours).
    """
    return JsonResponse({"status": "ok", "version": settings.APP_VERSION})


# TEMPORARY (2026-12-20): measures where the client IP comes from behind Render's
# proxies, to fix the rate limit (docs/lessons.md). Remove with DJANGO_DEBUG_IP.
_IP_HEADERS = ("REMOTE_ADDR", "HTTP_X_FORWARDED_FOR", "HTTP_CF_CONNECTING_IP", "HTTP_TRUE_CLIENT_IP")


@api_view(["GET"])  # a DRF view, so the same 120/min rate limit applies to it
def debug_client_ip(request):
    """Shows the caller only their own IP headers and the key the rate limit counts them by.

    Off (404) unless DJANGO_DEBUG_IP=1: it is a measuring tool, not a feature.
    """
    if not settings.DEBUG_CLIENT_IP:
        raise Http404
    return Response({
        "headers": {name: request.META.get(name) for name in _IP_HEADERS},
        "throttle_ident": AnonRateThrottle().get_ident(request),
        "num_proxies": api_settings.NUM_PROXIES,
    })
