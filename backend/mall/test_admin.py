from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Category, Floor, MallInfo, Product, Promotion, Store, Zone


class AdminPagesTests(TestCase):
    """Protects: every admin page opens (no broken list_display, inline or filter)."""

    @classmethod
    def setUpTestData(cls):
        cls.admin = get_user_model().objects.create_superuser("boss", password="x-Long-pass-123")
        floor = Floor.objects.create(number=1, name_uz="1-qavat", width=1000, height=600)
        cls.store = Store.objects.create(name="Adidas", slug="adidas")
        Category.objects.create(name_uz="Kiyim", slug="kiyim")
        Zone.objects.create(floor=floor, code="A-1", svg_path="M0 0 H10 V10 Z", marker_x=5, marker_y=5, store=cls.store)
        Product.objects.create(store=cls.store, name_uz="Krossovka", price=900000)
        now = timezone.now()
        Promotion.objects.create(store=cls.store, title_uz="-20%", starts_at=now, ends_at=now + timedelta(days=3))
        MallInfo(name_uz="Legenda Mall", address_uz="Toshkent", opening_hours="10:00–22:00", phone="+998 71 000 00 00").save()

    def setUp(self):
        self.client.force_login(self.admin)

    def test_list_and_change_pages_open(self):
        for model in (MallInfo, Floor, Zone, Category, Store, Product, Promotion, get_user_model()):
            meta = model._meta
            with self.subTest(model=meta.label):
                url = reverse(f"admin:{meta.app_label}_{meta.model_name}_changelist")
                self.assertEqual(self.client.get(url).status_code, 200)
                obj = model.objects.first()
                url = reverse(f"admin:{meta.app_label}_{meta.model_name}_change", args=[obj.pk])
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_store_search_works(self):
        url = reverse("admin:mall_store_changelist") + "?q=adid"
        self.assertContains(self.client.get(url), "Adidas")

    def test_second_mall_info_cannot_be_added(self):
        url = reverse("admin:mall_mallinfo_add")
        self.assertEqual(self.client.get(url).status_code, 403)

    def test_anonymous_user_is_sent_to_login(self):
        self.client.logout()
        response = self.client.get(reverse("admin:mall_store_changelist"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("admin:login"), response["Location"])
