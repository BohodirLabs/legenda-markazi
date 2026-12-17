from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone

from .models import Floor, MallInfo, Product, Promotion, Store, Zone


def make_store(slug="adidas", **kwargs):
    return Store.objects.create(name=kwargs.pop("name", slug.title()), slug=slug, **kwargs)


class PromotionActiveTests(TestCase):
    """Protects F6: only current promotions of visible stores are shown."""

    def setUp(self):
        self.now = timezone.now()
        self.store = make_store()

    def promo(self, title, start_days, end_days, store=None, **kwargs):
        return Promotion.objects.create(
            store=store or self.store,
            title_uz=title,
            starts_at=self.now + timedelta(days=start_days),
            ends_at=self.now + timedelta(days=end_days),
            **kwargs,
        )

    def test_only_current_promotions_are_active(self):
        current = self.promo("current", -1, 1)
        self.promo("expired", -10, -1)
        self.promo("future", 1, 10)
        self.promo("hidden", -1, 1, is_hidden=True)
        hidden_store = make_store("hidden-store", is_hidden=True)
        self.promo("of hidden store", -1, 1, store=hidden_store)

        self.assertEqual(list(Promotion.objects.active(self.now)), [current])

    def test_promotion_ends_exactly_at_ends_at(self):
        promo = self.promo("edge", -1, 1)
        self.assertNotIn(promo, Promotion.objects.active(promo.ends_at))
        self.assertIn(promo, Promotion.objects.active(promo.starts_at))

    def test_end_before_start_is_rejected_by_database(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.promo("broken", 2, 1)


class VisibilityTests(TestCase):
    def test_hidden_store_is_not_visible(self):
        shown = make_store("shown")
        make_store("hidden", is_hidden=True)
        self.assertEqual(list(Store.objects.visible()), [shown])

    def test_products_of_hidden_store_are_not_visible(self):
        shown = make_store("shown")
        hidden = make_store("hidden", is_hidden=True)
        ok = Product.objects.create(store=shown, name_uz="Ko'ylak", price=150000)
        Product.objects.create(store=shown, name_uz="Yashirin", price=1, is_hidden=True)
        Product.objects.create(store=hidden, name_uz="Shim", price=200000)
        self.assertEqual(list(Product.objects.visible()), [ok])


class ZoneTests(TestCase):
    def setUp(self):
        self.floor = Floor.objects.create(number=1, name_uz="1-qavat", width=1000, height=600)

    def zone(self, **kwargs):
        data = dict(floor=self.floor, code="A-1", svg_path="M0 0 H100 V50 Z", marker_x=50, marker_y=25)
        data.update(kwargs)
        return Zone(**data)

    def test_valid_svg_path_passes(self):
        self.zone(svg_path="M 10,20 L 30.5 -4e2 C1 2 3 4 5 6 z").full_clean()

    def test_svg_path_with_markup_is_rejected(self):
        # Protects against XSS: the path is put into the map's SVG markup.
        for bad in ['M0 0"/><script>alert(1)</script>', "M0 0 onload=alert(1)"]:
            with self.assertRaises(ValidationError):
                self.zone(svg_path=bad).full_clean()

    def test_zone_code_is_unique_per_floor(self):
        self.zone().save()
        other_floor = Floor.objects.create(number=2, name_uz="2-qavat", width=1000, height=600)
        self.zone(floor=other_floor).save()  # same code on another floor is fine
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.zone().save()

    def test_store_can_have_only_one_zone(self):
        store = make_store()
        self.zone(store=store).save()
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.zone(code="A-2", store=store).save()


class MallInfoTests(TestCase):
    def test_mall_info_is_a_single_row(self):
        data = dict(name_uz="Legenda Mall", address_uz="Toshkent", opening_hours="10:00–22:00", phone="+998 71 000 00 00")
        MallInfo(**data).save()
        MallInfo(**{**data, "name_uz": "Yangi nom"}).save()
        self.assertEqual(MallInfo.objects.count(), 1)
        self.assertEqual(MallInfo.load().name_uz, "Yangi nom")


class TenantLinkTests(TestCase):
    def test_deleting_store_keeps_tenant_user(self):
        store = make_store()
        user = get_user_model().objects.create_user("tenant1", store=store)
        store.delete()
        user.refresh_from_db()
        self.assertIsNone(user.store)
