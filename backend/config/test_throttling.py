from concurrent.futures import ThreadPoolExecutor

from django.core.cache import cache
from django.test import SimpleTestCase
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
