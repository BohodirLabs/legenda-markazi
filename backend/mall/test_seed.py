from io import StringIO

from django.core.management import call_command
from django.test import TestCase

from .models import MallInfo, Product, Promotion, Store, Zone


class SeedDemoTests(TestCase):
    """Protects the demo: the seed is complete and can be run again safely."""

    def seed(self):
        call_command("seed_demo", stdout=StringIO())

    def test_creates_demo_mall(self):
        self.seed()
        self.assertEqual(Store.objects.count(), 12)
        self.assertEqual(Zone.objects.filter(store__isnull=False).count(), 12)
        self.assertEqual(self.client.get("/api/v1/promotions").json()[0]["store"], "atelier-nur")
        self.assertEqual(len(self.client.get("/api/v1/stores").json()), 12)

    def test_running_twice_creates_no_duplicates(self):
        self.seed()
        self.seed()
        self.assertEqual(Store.objects.count(), 12)
        self.assertEqual(Zone.objects.count(), 12)
        self.assertEqual(Product.objects.count(), 24)
        self.assertEqual(Promotion.objects.count(), 3)

    def test_keeps_mall_info_edited_in_admin(self):
        self.seed()
        mall = MallInfo.load()
        mall.phone = "+998 71 111 11 11"
        mall.save()
        self.seed()
        self.assertEqual(MallInfo.load().phone, "+998 71 111 11 11")

    def test_demo_stores_are_searchable_in_cyrillic(self):
        self.seed()
        found = [s["slug"] for s in self.client.get("/api/v1/stores?q=Пассо").json()]
        self.assertEqual(found, ["passo"])

    def test_if_empty_keeps_existing_data(self):
        """Protects admin edits on Render: each deploy runs seed_demo --if-empty."""
        Store.objects.create(name="Mine", slug="mine")
        call_command("seed_demo", "--if-empty", stdout=StringIO())
        self.assertEqual(list(Store.objects.values_list("slug", flat=True)), ["mine"])
