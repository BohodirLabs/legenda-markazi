from django.test import TestCase

from .models import Category, Floor, MallInfo, Store, Zone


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
