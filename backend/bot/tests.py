"""Protects the bot's webhook: only Telegram gets in, and an update runs once."""

import json
from datetime import timedelta
from unittest.mock import patch

from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from mall.models import Category, Floor, MallInfo, Promotion, Store, Zone

from .models import BotUser, ProcessedUpdate
from .texts import MENU, MENU_BUTTONS, TEXTS
from .views import KEEP_PROCESSED, MAX_PER_MINUTE

SECRET = "test-only-" + "x" * 32
URL = "/telegram/webhook"


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET)
class WebhookTests(TestCase):
    def setUp(self):
        cache.clear()  # the message counters and the cleanup mark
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

    def update(self, update_id, chat):
        return {"update_id": update_id, "message": {"chat": {"id": chat, "type": "private"}}}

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
            self.assertEqual(self.send(self.update(7, chat=5)).json(), reply)
        self.handle.assert_called_once()

    def test_saved_reply_never_goes_to_another_chat(self):
        # The same id from another bot (test bot -> real bot): a new person, a new answer.
        self.handle.side_effect = lambda u: {"method": "sendMessage", "chat_id": u["message"]["chat"]["id"], "text": "x"}
        for chat in (5, 6, 6):  # the third is a retry of the second
            self.assertEqual(self.send(self.update(7, chat=chat)).json()["chat_id"], chat)
        self.assertEqual(self.handle.call_count, 2)

    def test_one_chat_cannot_flood_the_bot(self):
        with patch("bot.views.time.time", return_value=1_000_000) as clock:
            for i in range(MAX_PER_MINUTE + 5):
                # 200 even when dropped: otherwise Telegram repeats it.
                self.assertEqual(self.send(self.update(i, chat=5)).status_code, 200)
            self.assertEqual(self.handle.call_count, MAX_PER_MINUTE)
            self.assertEqual(ProcessedUpdate.objects.count(), MAX_PER_MINUTE)  # dropped ones write nothing
            self.send(self.update(100, chat=6))  # others are not affected
            self.assertEqual(self.handle.call_count, MAX_PER_MINUTE + 1)
            clock.return_value += 60  # the next minute
            self.send(self.update(101, chat=5))
            self.assertEqual(self.handle.call_count, MAX_PER_MINUTE + 2)

    def test_old_updates_are_deleted_and_fresh_ones_kept(self):
        now = timezone.now()
        for update_id, age in ((1, KEEP_PROCESSED + timedelta(minutes=1)), (2, KEEP_PROCESSED - timedelta(minutes=1))):
            ProcessedUpdate.objects.create(update_id=update_id)
            ProcessedUpdate.objects.filter(pk=update_id).update(created_at=now - age)
        self.send({"update_id": 1})  # an old id that came back is a new update
        self.handle.assert_called_once()
        self.send({"update_id": 2})  # still remembered
        self.handle.assert_called_once()

    def test_cleanup_runs_at_most_once_an_hour(self):
        self.send({"update_id": 1})
        ProcessedUpdate.objects.update(created_at=timezone.now() - KEEP_PROCESSED * 2)
        self.send({"update_id": 2})
        self.assertEqual(ProcessedUpdate.objects.count(), 2)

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
class Conversation(TestCase):
    """A person writing to the bot through the real webhook. Holds no tests itself."""

    def setUp(self):
        cache.clear()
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


class MenuTests(Conversation):
    """Protects the conversation: language first, then a menu in that language."""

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
        for text in ("/help", None):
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


class StoreSearchTests(Conversation):
    """Protects the search: the same stores as on the site, hidden ones never."""

    @classmethod
    def setUpTestData(cls):
        MallInfo(name_uz="Legenda", address_uz="Toshkent", opening_hours="10:00–22:00", phone="+998 71 000 00 00").save()
        cls.shoes = Category.objects.create(slug="shoes", name_uz="Oyoq kiyim", name_ru="Обувь")
        cls.home = Category.objects.create(slug="home", name_uz="Uy uchun")
        Category.objects.create(slug="empty", name_uz="Bo'sh")
        cls.passo = Store.objects.create(name="Passo", slug="passo", phone="+998 71 111 11 11", telegram="passo_uz")
        cls.pasta = Store.objects.create(name="Pasta", slug="pasta", opening_hours="09:00–20:00")
        cls.hidden = Store.objects.create(name="Yashirin", slug="yashirin", is_hidden=True)
        cls.passo.categories.add(cls.shoes)
        cls.pasta.categories.add(cls.home)
        cls.hidden.categories.add(cls.shoes)
        floor = Floor.objects.create(number=1, name_uz="1-qavat", width=100, height=100)
        Zone.objects.create(floor=floor, code="A-3", svg_path="M0 0 H9 V9 Z", marker_x=5, marker_y=5, store=cls.passo)

    def setUp(self):
        super().setUp()
        self.say("🇺🇿 O'zbekcha")

    def links(self, reply):
        return [row[0]["url"] for row in reply["reply_markup"]["inline_keyboard"]]

    def assert_card_of(self, reply, store):
        self.assertEqual(reply["text"].splitlines()[0], store.name)
        self.assertIn(f"https://site.example/uz/stores/{store.slug}", self.links(reply))

    def test_name_is_found_in_latin_cyrillic_and_with_a_typo(self):
        for text in ("passo", "Пассо", "pasoo"):
            with self.subTest(text=text):
                reply = self.say(text)
                if "keyboard" in reply["reply_markup"]:  # a near match may be listed too
                    self.assertEqual(self.buttons(reply)[0], "🏬 Passo")
                else:
                    self.assert_card_of(reply, self.passo)

    def test_several_matches_become_buttons_that_open_the_card(self):
        reply = self.say("pas")
        self.assertEqual(set(self.buttons(reply)), {"🏬 Passo", "🏬 Pasta", MENU_BUTTONS["uz"]})
        self.assert_card_of(self.say("🏬 Pasta"), self.pasta)

    def test_card_shows_place_hours_contacts_and_running_promotions(self):
        now = timezone.now()
        for title, start, end in (("-20%", -1, 1), ("Tugagan", -5, -1), ("Kelasi", 1, 5)):
            Promotion.objects.create(store=self.passo, title_uz=title, starts_at=now + timedelta(days=start),
                                     ends_at=now + timedelta(days=end))
        until = timezone.localtime(now + timedelta(days=1)).strftime("%d.%m")
        reply = self.say("🏬 Passo")
        self.assertEqual(reply["text"].splitlines(), [
            "Passo", "Oyoq kiyim", "📍 1-qavat, A-3 zona", "🕙 10:00–22:00", "📞 +998 71 111 11 11",
            "✈️ @passo_uz", f"🏷 -20% ({until} gacha)",
        ])
        self.assertEqual(self.links(reply), ["https://site.example/uz/map?store=passo",
                                             "https://site.example/uz/stores/passo"])

    def test_store_without_a_zone_has_no_map_button_and_keeps_its_own_hours(self):
        reply = self.say("🏬 Pasta")
        self.assertEqual(self.links(reply), ["https://site.example/uz/stores/pasta"])
        self.assertIn("🕙 09:00–20:00", reply["text"])

    def test_categories_with_visible_stores_are_offered(self):
        self.pasta.is_hidden = True
        self.pasta.save()
        reply = self.say(MENU["uz"]["find"])
        self.assertEqual(self.buttons(reply), ["📂 Oyoq kiyim", MENU_BUTTONS["uz"]])

    def test_category_opens_its_stores_from_a_button_in_either_language(self):
        for text in ("📂 Oyoq kiyim", "📂 Обувь"):
            with self.subTest(text=text):
                self.assert_card_of(self.say(text), self.passo)

    def test_hidden_store_is_never_shown(self):
        for text in ("yashirin", "🏬 Yashirin"):
            with self.subTest(text=text):
                self.assertEqual(self.say(text)["text"], TEXTS["uz"]["nothing"])

    def test_nothing_found_and_odd_input(self):
        for text in ("qwertyuiop", "!!!", "📂 Yo'q", "📂", "🏬", "x" * 4096):
            with self.subTest(text=text[:12]):
                self.assertEqual(self.say(text)["text"], TEXTS["uz"]["nothing"])

    def test_menu_button_returns_to_the_menu(self):
        self.assertEqual(self.buttons(self.say(MENU_BUTTONS["uz"])), list(MENU["uz"].values()))
