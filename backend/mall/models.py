"""Mall content: floors, map zones, categories, stores and their content.

Conventions (ARCHITECTURE.md section 3):
- Translated fields come in pairs: `<name>_uz` (required) and `<name>_ru`.
- Nothing is deleted to hide it: `is_hidden` hides a store, product or promotion.
- A promotion is "active" by its dates; no stored flag (see Promotion.objects.active).
"""

from django.contrib.postgres.indexes import GinIndex
from django.db import models
from django.db.models import F, Q
from django.utils import timezone

from .translit import normalize
from .validators import (
    IMAGE_HELP_TEXT,
    phone_validator,
    svg_path_validator,
    telegram_validator,
    validate_image_upload,
)


def uploaded_image_field(**kwargs):
    """ImageField with the upload rules (type and size), the same for every image."""
    return models.ImageField(validators=[validate_image_upload], help_text=IMAGE_HELP_TEXT, **kwargs)


class MallInfo(models.Model):
    """The mall itself. Exactly one row (pk=1); use MallInfo.load()."""

    name_uz = models.CharField(max_length=100)
    name_ru = models.CharField(max_length=100, blank=True)
    address_uz = models.CharField(max_length=255)
    address_ru = models.CharField(max_length=255, blank=True)
    opening_hours = models.CharField(max_length=50, help_text="e.g. 10:00–22:00")
    phone = models.CharField(max_length=20, validators=[phone_validator])
    telegram = models.CharField(max_length=32, blank=True, validators=[telegram_validator])
    hero_image = uploaded_image_field(upload_to="mall/", blank=True)

    class Meta:
        verbose_name = "mall info"
        verbose_name_plural = "mall info"

    def __str__(self):
        return self.name_uz

    def save(self, *args, **kwargs):
        self.pk = 1  # singleton: always the same row
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        return cls.objects.filter(pk=1).first()


class Floor(models.Model):
    number = models.SmallIntegerField(unique=True, help_text="0 = ground floor, -1 = basement")
    name_uz = models.CharField(max_length=50)
    name_ru = models.CharField(max_length=50, blank=True)
    # Size of the floor plan; used as the SVG viewBox "0 0 width height".
    width = models.PositiveIntegerField()
    height = models.PositiveIntegerField()

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return self.name_uz


class Category(models.Model):
    name_uz = models.CharField(max_length=60)
    name_ru = models.CharField(max_length=60, blank=True)
    slug = models.SlugField(max_length=60, unique=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name_uz"]
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name_uz


class StoreQuerySet(models.QuerySet):
    def visible(self):
        return self.filter(is_hidden=False)


class Store(models.Model):
    # Brand names are usually written the same way in both languages.
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    categories = models.ManyToManyField(Category, related_name="stores", blank=True)
    description_uz = models.TextField(blank=True)
    description_ru = models.TextField(blank=True)
    keywords = models.TextField(
        blank=True, help_text="Extra search words, e.g. goods types or other spellings."
    )
    opening_hours = models.CharField(max_length=50, blank=True, help_text="Empty = mall hours")
    phone = models.CharField(max_length=20, blank=True, validators=[phone_validator])
    telegram = models.CharField(max_length=32, blank=True, validators=[telegram_validator])
    logo = uploaded_image_field(upload_to="stores/logos/", blank=True)
    # Normalized Latin lowercase name + keywords; filled in save(). See translit.py.
    search_text = models.TextField(blank=True, editable=False)
    is_hidden = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = StoreQuerySet.as_manager()

    class Meta:
        ordering = ["name"]
        indexes = [
            # Trigram index: fast "similar text" search, also with typos.
            GinIndex(name="store_search_trgm", fields=["search_text"], opclasses=["gin_trgm_ops"]),
        ]

    def __str__(self):
        return self.name

    def build_search_text(self) -> str:
        return normalize(f"{self.name} {self.keywords}")

    def save(self, *args, **kwargs):
        self.search_text = self.build_search_text()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and {"name", "keywords"} & set(update_fields):
            kwargs["update_fields"] = {*update_fields, "search_text"}
        super().save(*args, **kwargs)


class Zone(models.Model):
    """A shape on a floor plan. A store may be linked to one zone."""

    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name="zones")
    code = models.CharField(max_length=20, help_text="e.g. A-12")
    svg_path = models.TextField(validators=[svg_path_validator])
    # Where the red marker is drawn (floor plan coordinates).
    marker_x = models.FloatField()
    marker_y = models.FloatField()
    store = models.OneToOneField(
        Store, on_delete=models.SET_NULL, null=True, blank=True, related_name="zone"
    )

    class Meta:
        ordering = ["floor__number", "code"]
        constraints = [
            models.UniqueConstraint(fields=["floor", "code"], name="unique_zone_code_per_floor"),
        ]

    def __str__(self):
        return f"{self.floor.number} / {self.code}"


class StorePhoto(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="photos")
    image = uploaded_image_field(upload_to="stores/photos/")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.store} #{self.order}"


class ProductQuerySet(models.QuerySet):
    def visible(self):
        return self.filter(is_hidden=False, store__is_hidden=False)


class Product(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="products")
    name_uz = models.CharField(max_length=120)
    name_ru = models.CharField(max_length=120, blank=True)
    price = models.PositiveIntegerField(help_text="In so'm, whole number")
    is_available = models.BooleanField(default=True)
    image = uploaded_image_field(upload_to="products/", blank=True)
    is_hidden = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ProductQuerySet.as_manager()

    class Meta:
        ordering = ["store", "name_uz"]

    def __str__(self):
        return self.name_uz


class PromotionQuerySet(models.QuerySet):
    def active(self, now=None):
        """Promotions shown to visitors: started, not ended, not hidden, store visible."""
        now = now or timezone.now()
        return self.filter(
            is_hidden=False,
            store__is_hidden=False,
            starts_at__lte=now,
            ends_at__gt=now,
        )


class Promotion(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="promotions")
    title_uz = models.CharField(max_length=120)
    title_ru = models.CharField(max_length=120, blank=True)
    conditions_uz = models.TextField(blank=True)
    conditions_ru = models.TextField(blank=True)
    banner = uploaded_image_field(upload_to="promotions/", blank=True)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    is_hidden = models.BooleanField(default=False)

    objects = PromotionQuerySet.as_manager()

    class Meta:
        ordering = ["-starts_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(ends_at__gt=F("starts_at")),
                name="promotion_ends_after_start",
            ),
        ]

    def __str__(self):
        return self.title_uz
