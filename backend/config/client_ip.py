"""The visitor's real IP address, for the login lockout (django-axes).

Behind Render, REMOTE_ADDR is the load balancer, the same for every visitor:
locking it out would lock out everyone. The real address is in X-Forwarded-For,
but only the part our own proxies added can be trusted; anything to its left
was written by the client and can be faked.

The rule is the same as the API rate limit (DRF NUM_PROXIES, set from
DJANGO_NUM_PROXIES): take the address NUM_PROXIES places from the right.
One difference on purpose: with NUM_PROXIES unset (local, no proxy) the header
is ignored instead of trusted, so it can never be used to dodge the lockout.
"""

from django.conf import settings


def client_ip(request) -> str | None:
    remote_addr = request.META.get("REMOTE_ADDR")
    num_proxies = getattr(settings, "REST_FRAMEWORK", {}).get("NUM_PROXIES")
    forwarded = request.headers.get("x-forwarded-for")
    if not num_proxies or not forwarded:
        return remote_addr
    addrs = [a.strip() for a in forwarded.split(",")]
    return addrs[-min(num_proxies, len(addrs))] or remote_addr
