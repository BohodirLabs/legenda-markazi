from django.conf import settings
from django.test import SimpleTestCase


class HealthTests(SimpleTestCase):
    """Protects the deploy check: GET /health answers 200 with the real version."""

    def test_health_returns_ok_and_version(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        expected = (settings.REPO_DIR / "VERSION").read_text(encoding="utf-8").strip()
        self.assertEqual(response.json(), {"status": "ok", "version": expected})

    def test_health_rejects_post(self):
        self.assertEqual(self.client.post("/health").status_code, 405)
