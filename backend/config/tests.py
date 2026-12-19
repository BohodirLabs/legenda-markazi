from django.conf import settings
from django.test import SimpleTestCase, override_settings


class HealthTests(SimpleTestCase):
    """Protects the deploy check: GET /health answers 200 with the real version."""

    def test_health_returns_ok_and_version(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        expected = (settings.REPO_DIR / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(response.json(), {"status": "ok", "version": expected})

    def test_health_rejects_post(self):
        self.assertEqual(self.client.post("/health").status_code, 405)


class CorsTests(SimpleTestCase):
    """Protects the typo search: the site may call the API from a browser, other sites may not."""

    def test_health_has_no_cors_header(self):
        response = self.client.get("/health", headers={"Origin": "http://localhost:3000"})
        # /health is outside /api/, so no CORS header there.
        self.assertNotIn("access-control-allow-origin", response.headers)

    def test_api_allows_the_site(self):
        response = self.client.options(
            "/api/v1/categories",
            headers={"Origin": "http://localhost:3000", "Access-Control-Request-Method": "GET"},
        )
        self.assertEqual(response.headers.get("access-control-allow-origin"), "http://localhost:3000")

    def test_api_refuses_other_sites(self):
        response = self.client.options(
            "/api/v1/categories",
            headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "GET"},
        )
        self.assertNotIn("access-control-allow-origin", response.headers)


@override_settings(SECURE_SSL_REDIRECT=True, SECURE_REDIRECT_EXEMPT=[r"^health$"])
class HttpsRedirectTests(SimpleTestCase):
    """Protects the Render deploy: plain HTTP goes to HTTPS, except the health check."""

    def test_api_redirects_to_https(self):
        response = self.client.get("/api/v1/categories")
        self.assertEqual(response.status_code, 301)
        self.assertTrue(response["Location"].startswith("https://"))

    def test_health_is_not_redirected(self):
        self.assertEqual(self.client.get("/health").status_code, 200)


class DebugClientIpTests(SimpleTestCase):
    """Protects the TEMPORARY measuring endpoint: hidden unless switched on, shows only the caller's IP data."""

    def test_off_by_default(self):
        self.assertEqual(self.client.get("/debug/client-ip").status_code, 404)

    @override_settings(DEBUG_CLIENT_IP=True)
    def test_shows_caller_headers_and_throttle_key(self):
        response = self.client.get("/debug/client-ip", headers={"X-Forwarded-For": "203.0.113.7, 10.0.0.1"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["headers"]["HTTP_X_FORWARDED_FOR"], "203.0.113.7, 10.0.0.1")
        self.assertEqual(set(data), {"headers", "throttle_ident", "num_proxies"})
