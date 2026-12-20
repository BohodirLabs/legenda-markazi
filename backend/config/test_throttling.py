from concurrent.futures import ThreadPoolExecutor

from django.core.cache import cache
from django.test import SimpleTestCase, override_settings
from rest_framework.request import Request
from rest_framework.test import APIRequestFactory

from rest_framework.throttling import AnonRateThrottle


class AnonThrottleTests(SimpleTestCase):
    """Protects the public API limit: exactly 120 per minute per IP, even with threads."""

    def setUp(self):
        cache.clear()
        self.factory = APIRequestFactory()

    def allow(self, ip="203.0.113.5"):
        request = Request(self.factory.get("/api/v1/stores", REMOTE_ADDR=ip))
        return AnonRateThrottle().allow_request(request, view=None)

    def test_exact_limit_under_concurrency(self):
        # 16 threads at once in one process (Render runs 1 worker x 4 threads).
        with ThreadPoolExecutor(max_workers=16) as pool:
            results = list(pool.map(lambda _: self.allow(), range(200)))
        self.assertEqual(results.count(True), 120)

    def test_each_ip_has_its_own_limit(self):
        for _ in range(120):
            self.allow("203.0.113.5")
        self.assertFalse(self.allow("203.0.113.5"))
        self.assertTrue(self.allow("198.51.100.7"))


# The real X-Forwarded-For shape on Render, measured 2026-12-20 with /debug/client-ip:
# "<client>, <Cloudflare edge>, <Render load balancer>". Edge and balancer IPs change
# between requests; with NUM_PROXIES=1 the limit counted the balancer, not the visitor.
@override_settings(REST_FRAMEWORK={"NUM_PROXIES": 3})
class RenderProxyChainTests(SimpleTestCase):
    """Protects the per-visitor limit behind Render: count the visitor, not the proxies."""

    def ident(self, xff):
        request = Request(APIRequestFactory().get("/", HTTP_X_FORWARDED_FOR=xff, REMOTE_ADDR="127.0.0.1"))
        return AnonRateThrottle().get_ident(request)

    def test_visitor_ip_is_the_key_whatever_proxy_served_it(self):
        self.assertEqual(self.ident("198.51.100.4, 172.71.0.1, 10.29.0.1"), "198.51.100.4")
        self.assertEqual(self.ident("198.51.100.4, 172.68.0.9, 10.29.0.7"), "198.51.100.4")

    def test_fake_header_from_the_visitor_is_ignored(self):
        # A client's own X-Forwarded-For is put in front; the real IP stays third from the end.
        self.assertEqual(self.ident("203.0.113.9, 198.51.100.4, 172.68.0.9, 10.29.0.7"), "198.51.100.4")
