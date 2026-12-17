import json
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase, TestCase

from .models import Store
from .search import search_stores
from .translit import normalize

CASES_FILE = Path(settings.BASE_DIR).parent / "shared" / "translit-cases.json"


class NormalizeTests(SimpleTestCase):
    """Protects TZ 8: Latin and Cyrillic give the same search text.
    The same file is used by the TypeScript test (Stage 2)."""

    def test_shared_cases(self):
        cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))["normalize"]
        self.assertGreater(len(cases), 20)
        for case in cases:
            with self.subTest(input=case["input"]):
                self.assertEqual(normalize(case["input"]), case["expected"])


class StoreSearchTextTests(TestCase):
    def test_search_text_is_filled_on_save(self):
        store = Store.objects.create(name="Адидас Оригиналс", slug="adidas", keywords="Krossovka, Кроссовки")
        self.assertEqual(store.search_text, "adidas originals krossovka krossovki")

    def test_search_text_follows_name_change_with_update_fields(self):
        store = Store.objects.create(name="Old", slug="s")
        store.name = "Zara"
        store.save(update_fields=["name"])
        store.refresh_from_db()
        self.assertEqual(store.search_text, "zara")


class StoreSearchTests(TestCase):
    """Stage 1 definition of done: one store is found when written in Latin,
    in Cyrillic and with one wrong letter."""

    @classmethod
    def setUpTestData(cls):
        cls.adidas = Store.objects.create(name="Adidas", slug="adidas", keywords="krossovka sport kiyim")
        cls.zara = Store.objects.create(name="Zara", slug="zara", keywords="kiyim ayollar")
        cls.choyxona = Store.objects.create(name="Milliy Choyxona", slug="choyxona", keywords="ovqat choy palov")
        cls.hidden = Store.objects.create(name="Adidas Outlet", slug="outlet", is_hidden=True)

    def names(self, query):
        return [s.name for s in search_stores(query)]

    def test_latin_cyrillic_and_typo_find_the_same_store(self):
        for query in ["adidas", "ADIDAS", "Адидас", "adidaz", "addidas", "адидaс"]:
            with self.subTest(query=query):
                self.assertEqual(self.names(query)[:1], ["Adidas"])

    def test_part_of_word_and_keywords(self):
        self.assertEqual(self.names("adi"), ["Adidas"])
        self.assertEqual(self.names("палов"), ["Milliy Choyxona"])
        self.assertEqual(self.names("чойхона"), ["Milliy Choyxona"])

    def test_keyword_shared_by_two_stores(self):
        self.assertEqual(set(self.names("kiyim")), {"Adidas", "Zara"})

    def test_unrelated_words_find_nothing(self):
        for query in ["televizor", "xyz", "apteka"]:
            with self.subTest(query=query):
                self.assertEqual(self.names(query), [])

    def test_hidden_store_is_never_found(self):
        self.assertNotIn("Adidas Outlet", self.names("outlet"))
        self.assertNotIn("Adidas Outlet", self.names("adidas"))

    def test_empty_or_punctuation_query_finds_nothing(self):
        for query in ["", "   ", "!!!", None]:
            with self.subTest(query=query):
                self.assertEqual(self.names(query), [])
