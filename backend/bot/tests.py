"""Protects the bot's webhook: only Telegram gets in, and an update runs once."""

import json
from unittest.mock import patch

from django.test import Client, TestCase, override_settings

from .models import ProcessedUpdate

SECRET = "test-only-" + "x" * 32
URL = "/telegram/webhook"


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET)
class WebhookTests(TestCase):
    def setUp(self):
        # Like the real Telegram: no CSRF token, and a handler error is an HTTP 500.
        self.client = Client(enforce_csrf_checks=True, raise_request_exception=False)
        patcher = patch("bot.handlers.handle_update")
        self.handle = patcher.start()
        self.addCleanup(patcher.stop)

    def send(self, body, secret=SECRET):
        headers = {} if secret is None else {"X-Telegram-Bot-Api-Secret-Token": secret}
        data = body if isinstance(body, (str, bytes)) else json.dumps(body)
        return self.client.post(URL, data, content_type="application/json", headers=headers)

    def assert_nothing_happened(self):
        self.handle.assert_not_called()
        self.assertFalse(ProcessedUpdate.objects.exists())

    def test_update_reaches_the_handler(self):
        update = {"update_id": 7, "message": {"text": "Пассо"}}
        self.assertEqual(self.send(update).status_code, 200)
        self.handle.assert_called_once_with(update)

    def test_same_update_id_is_handled_once(self):
        for _ in range(2):
            self.assertEqual(self.send({"update_id": 7}).status_code, 200)
        self.handle.assert_called_once()

    def test_failed_update_is_handled_on_the_retry(self):
        self.handle.side_effect = [RuntimeError("boom"), None]
        with self.assertLogs("django.request", "ERROR"):
            self.assertEqual(self.send({"update_id": 7}).status_code, 500)
        self.assertEqual(self.send({"update_id": 7}).status_code, 200)
        self.assertEqual(self.handle.call_count, 2)

    def test_wrong_or_missing_secret_is_refused(self):
        for secret in (None, "", "wrong", SECRET + "x", "сир"):
            with self.subTest(secret=secret):
                self.assertEqual(self.send({"update_id": 7}, secret=secret).status_code, 403)
        self.assert_nothing_happened()

    def test_webhook_is_off_without_a_long_secret(self):
        for secret in ("", "short"):
            with self.subTest(secret=secret), override_settings(TELEGRAM_WEBHOOK_SECRET=secret):
                self.assertEqual(self.send({"update_id": 7}, secret=secret).status_code, 404)
        self.assert_nothing_happened()

    def test_broken_body_is_refused(self):
        bodies = ("", "{", b"\xff\xfe", "[]", "null", {}, {"update_id": "7"}, {"update_id": True},
                  {"update_id": -1}, {"update_id": 2**63}, "[" * 200_000)
        for body in bodies:
            with self.subTest(body=str(body)[:30]):
                self.assertEqual(self.send(body).status_code, 400)
        self.assert_nothing_happened()

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(URL).status_code, 405)
