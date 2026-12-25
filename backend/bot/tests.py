"""Protects the bot's webhook: only Telegram gets in, and an update runs once."""

import json
from unittest.mock import patch

from django.test import Client, TestCase, override_settings

from mall.models import MallInfo

from .models import BotUser, ProcessedUpdate
from .texts import MENU, TEXTS

SECRET = "test-only-" + "x" * 32
URL = "/telegram/webhook"


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET)
class WebhookTests(TestCase):
    def setUp(self):
        # Like the real Telegram: no CSRF token, and a handler error is an HTTP 500.
        self.client = Client(enforce_csrf_checks=True, raise_request_exception=False)
        patcher = patch("bot.handlers.handle_update")
        self.handle = patcher.start()
        self.handle.return_value = None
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

    def test_retry_gets_the_same_reply(self):
        # The first answer may be lost on the way; the person must still get one.
        reply = {"method": "sendMessage", "chat_id": 5, "text": "Салом"}
        self.handle.return_value = reply
        for _ in range(2):
            self.assertEqual(self.send({"update_id": 7}).json(), reply)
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


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET, SITE_URL="https://site.example")
class MenuTests(TestCase):
    """Protects the conversation: language first, then a menu in that language."""

    def setUp(self):
        self.update_id = 0

    def say(self, text=None, user=5, **message):
        self.update_id += 1
        message = {"chat": {"id": user, "type": "private"}, **message}
        if text is not None:
            message["text"] = text
        response = self.client.post(
            URL, json.dumps({"update_id": self.update_id, "message": message}),
            content_type="application/json", headers={"X-Telegram-Bot-Api-Secret-Token": SECRET},
        )
        self.assertEqual(response.status_code, 200)
        return response.json() if response.content else None

    def buttons(self, reply):
        return [b["text"] for row in reply["reply_markup"]["keyboard"] for b in row]

    def test_new_person_is_asked_for_the_language(self):
        for text in ("/start", "Passo", None):
            with self.subTest(text=text):
                reply = self.say(text)
                self.assertEqual((reply["method"], reply["chat_id"]), ("sendMessage", 5))
                self.assertEqual(self.buttons(reply), ["🇺🇿 O'zbekcha", "🇷🇺 Русский"])

    def test_language_is_remembered_for_each_person(self):
        self.say("🇷🇺 Русский", user=5)
        self.say("🇺🇿 O'zbekcha", user=6)
        for user, language in ((5, "ru"), (6, "uz")):
            reply = self.say("/start", user=user)
            self.assertEqual(reply["text"], TEXTS[language]["welcome"])
            self.assertEqual(self.buttons(reply), list(MENU[language].values()))

    def test_language_can_be_changed(self):
        self.say("🇺🇿 O'zbekcha")
        self.assertIn("🇷🇺 Русский", self.buttons(self.say(MENU["uz"]["language"])))
        self.say("🇷🇺 Русский")
        self.assertEqual(BotUser.objects.get().language, "ru")
        # A button from the old Uzbek keyboard still works, and answers in Russian.
        self.assertEqual(self.say(MENU["uz"]["map"])["text"], TEXTS["ru"]["map"])

    def test_map_and_promotions_link_to_the_site_in_the_right_language(self):
        self.say("🇷🇺 Русский")
        for page in ("map", "promotions"):
            with self.subTest(page=page):
                button = self.say(MENU["ru"][page])["reply_markup"]["inline_keyboard"][0][0]
                self.assertEqual(button["url"], f"https://site.example/ru/{page}")

    def test_contacts_come_from_the_mall_info(self):
        self.say("🇷🇺 Русский")
        self.assertEqual(self.say(MENU["ru"]["contacts"])["text"], TEXTS["ru"]["no_contacts"])
        MallInfo(name_uz="Legenda", address_uz="Toshkent", address_ru="Ташкент", opening_hours="10:00–22:00",
                 phone="+998 71 000 00 00", telegram="legenda").save()
        self.assertEqual(
            self.say(MENU["ru"]["contacts"])["text"],
            "Legenda\nТашкент\nВремя работы: 10:00–22:00\n+998 71 000 00 00\n@legenda",
        )

    def test_unknown_text_shows_the_menu_again(self):
        self.say("🇺🇿 O'zbekcha")
        for text in ("asdf", None):
            with self.subTest(text=text):
                reply = self.say(text)
                self.assertEqual(reply["text"], TEXTS["uz"]["unknown"])
                self.assertEqual(self.buttons(reply), list(MENU["uz"].values()))

    def test_bot_is_silent_in_groups_and_on_odd_updates(self):
        self.assertIsNone(self.say("/start", chat={"id": -100, "type": "group"}))
        for chat in (None, "x", {"type": "private"}, {"id": "5", "type": "private"}):
            with self.subTest(chat=chat):
                self.assertIsNone(self.say("/start", chat=chat))
        self.assertFalse(BotUser.objects.exists())

    def test_both_languages_have_the_same_texts(self):
        self.assertEqual(TEXTS["uz"].keys(), TEXTS["ru"].keys())
        self.assertEqual(list(MENU["uz"]), list(MENU["ru"]))
