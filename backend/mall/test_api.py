from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from .models import Category, Floor, MallInfo, Product, Promotion, Store, Zone


class MallApiTests(TestCase):
    def test_404_until_filled_in(self):
        self.assertEqual(self.client.get("/api/v1/mall").status_code, 404)

    def test_returns_both_languages(self):
        MallInfo(
            name_uz="Legenda Mall", name_ru="Легенда Молл", address_uz="Toshkent",
            opening_hours="10:00–22:00", phone="+998 71 123 45 67",
        ).save()
        data = self.client.get("/api/v1/mall").json()
        self.assertEqual(data["name_uz"], "Legenda Mall")
        self.assertEqual(data["name_ru"], "Легенда Молл")
        self.assertEqual(data["opening_hours"], "10:00–22:00")


class CategoryApiTests(TestCase):
    def test_lists_categories_in_admin_order(self):
        Category.objects.create(name_uz="Poyabzal", slug="shoes", order=2)
        Category.objects.create(name_uz="Kiyim", slug="clothes", order=1)
        data = self.client.get("/api/v1/categories").json()
        self.assertEqual([c["slug"] for c in data], ["clothes", "shoes"])


class FloorApiTests(TestCase):
    """Protects the map: zones link to visible stores only, in a fixed number of queries."""

    def setUp(self):
        self.floor = Floor.objects.create(number=1, name_uz="1-qavat", width=1000, height=600)
        shown = Store.objects.create(name="Adidas", slug="adidas")
        hidden = Store.objects.create(name="Nike", slug="nike", is_hidden=True)
        for code, store in [("A-1", shown), ("A-2", hidden), ("A-3", None)]:
            Zone.objects.create(
                floor=self.floor, code=code, svg_path="M0 0 L10 0 L10 10 Z",
                marker_x=5, marker_y=5, store=store,
            )

    def test_zones_show_only_visible_store_slugs(self):
        floor = self.client.get("/api/v1/floors").json()[0]
        self.assertEqual(floor["width"], 1000)
        stores = {z["code"]: z["store"] for z in floor["zones"]}
        self.assertEqual(stores, {"A-1": "adidas", "A-2": None, "A-3": None})

    def test_no_n_plus_one(self):
        Floor.objects.create(number=2, name_uz="2-qavat", width=1000, height=600)
        # floors + zones with stores, however many floors and zones there are
        with self.assertNumQueries(2):
            self.client.get("/api/v1/floors")


class ReadOnlyTests(TestCase):
    def test_post_is_rejected(self):
        self.assertEqual(self.client.post("/api/v1/categories", {}).status_code, 405)

    def test_the_api_takes_no_password(self):
        # Security review 2026-12-21: with DRF's default Basic auth, the API was a
        # second place to guess passwords. Now any credentials are simply ignored.
        response = self.client.get("/api/v1/categories", HTTP_AUTHORIZATION="Basic Ym9zczp3cm9uZw==")
        self.assertEqual(response.status_code, 200)


def make_zone(floor, code, store):
    return Zone.objects.create(
        floor=floor, code=code, svg_path="M0 0 L10 0 L10 10 Z", marker_x=5, marker_y=5, store=store
    )


class StoreListApiTests(TestCase):
    def setUp(self):
        self.shoes = Category.objects.create(name_uz="Poyabzal", slug="shoes")
        floor1 = Floor.objects.create(number=1, name_uz="1-qavat", width=1000, height=600)
        floor2 = Floor.objects.create(number=2, name_uz="2-qavat", width=1000, height=600)
        self.adidas = Store.objects.create(name="Adidas", slug="adidas")
        self.adidas.categories.add(self.shoes)
        make_zone(floor1, "A-1", self.adidas)
        zara = Store.objects.create(name="Zara", slug="zara")
        make_zone(floor2, "B-1", zara)
        Store.objects.create(name="Nike", slug="nike", is_hidden=True)

    def slugs(self, url):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        return [s["slug"] for s in response.json()]

    def test_hidden_store_is_not_listed(self):
        self.assertEqual(self.slugs("/api/v1/stores"), ["adidas", "zara"])

    def test_item_shape(self):
        item = self.client.get("/api/v1/stores").json()[0]
        self.assertEqual(item["categories"], ["shoes"])
        self.assertEqual((item["floor"], item["zone"]), (1, "A-1"))
        self.assertEqual(item["search_text"], "adidas")

    def test_filter_by_category_and_floor(self):
        self.assertEqual(self.slugs("/api/v1/stores?category=shoes"), ["adidas"])
        self.assertEqual(self.slugs("/api/v1/stores?floor=2"), ["zara"])

    def test_bad_floor_is_400(self):
        self.assertEqual(self.client.get("/api/v1/stores?floor=abc").status_code, 400)

    def test_search_latin_cyrillic_and_typo(self):
        """Stage 1 'done' check: one store found by Latin, Cyrillic and one wrong letter."""
        for q in ["adidas", "Адидас", "adidaz"]:
            with self.subTest(q=q):
                self.assertEqual(self.slugs(f"/api/v1/stores?q={q}"), ["adidas"])

    def test_search_never_finds_hidden_store(self):
        self.assertEqual(self.slugs("/api/v1/stores?q=nike"), [])

    def test_empty_query_lists_all(self):
        self.assertEqual(self.slugs("/api/v1/stores?q="), ["adidas", "zara"])

    def test_query_count_does_not_grow(self):
        with self.assertNumQueries(2):  # stores with zone and floor + categories
            self.client.get("/api/v1/stores")


class StoreDetailAndPromotionApiTests(TestCase):
    """Stage 1 'done' check: expired promotions and hidden stores never reach the API."""

    def setUp(self):
        now = timezone.now()
        day = timedelta(days=1)
        self.store = Store.objects.create(name="Adidas", slug="adidas")
        Product.objects.create(store=self.store, name_uz="Krossovka", price=500_000)
        Product.objects.create(store=self.store, name_uz="Eski", price=1, is_hidden=True)
        for title, start, end, hidden in [
            ("Faol", now - day, now + day, False),
            ("Tugagan", now - 2 * day, now - day, False),
            ("Kelasi", now + day, now + 2 * day, False),
            ("Yashirin", now - day, now + day, True),
        ]:
            Promotion.objects.create(
                store=self.store, title_uz=title, starts_at=start, ends_at=end, is_hidden=hidden
            )
        hidden_store = Store.objects.create(name="Nike", slug="nike", is_hidden=True)
        Promotion.objects.create(
            store=hidden_store, title_uz="Nike aksiya", starts_at=now - day, ends_at=now + day
        )

    def test_detail_shows_only_visible_products_and_active_promotions(self):
        data = self.client.get("/api/v1/stores/adidas").json()
        self.assertEqual([p["name_uz"] for p in data["products"]], ["Krossovka"])
        self.assertEqual([p["title_uz"] for p in data["promotions"]], ["Faol"])
        self.assertIsNone(data["floor"])  # no zone linked yet

    def test_hidden_store_is_404(self):
        self.assertEqual(self.client.get("/api/v1/stores/nike").status_code, 404)

    def test_detail_query_count(self):
        # store+zone+floor, categories, photos, products, promotions
        with self.assertNumQueries(5):
            self.client.get("/api/v1/stores/adidas")

    def test_promotions_list_only_active(self):
        data = self.client.get("/api/v1/promotions").json()
        self.assertEqual([(p["title_uz"], p["store"]) for p in data], [("Faol", "adidas")])
