"""JSON shapes of the public read API.

Every text comes in both languages (`name_uz`, `name_ru`): the website keeps one
cached copy per page and picks the language itself, so the API needs no ?lang=.
"""

from rest_framework import serializers

from .models import Category, Floor, MallInfo, Product, Promotion, Store, StorePhoto, Zone


class MallInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MallInfo
        fields = [
            "name_uz", "name_ru", "address_uz", "address_ru",
            "opening_hours", "phone", "telegram", "hero_image",
        ]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["slug", "name_uz", "name_ru"]


class ZoneSerializer(serializers.ModelSerializer):
    # Only the slug: the map links to the store card. A hidden store gives null.
    store = serializers.SerializerMethodField()

    class Meta:
        model = Zone
        fields = ["code", "svg_path", "marker_x", "marker_y", "store"]

    def get_store(self, zone):
        store = zone.store
        return store.slug if store and not store.is_hidden else None


class FloorSerializer(serializers.ModelSerializer):
    zones = ZoneSerializer(many=True, read_only=True)

    class Meta:
        model = Floor
        fields = ["number", "name_uz", "name_ru", "width", "height", "zones"]


class StoreLocationMixin(serializers.Serializer):
    """Where the store is on the map; null when no zone is linked yet."""

    floor = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()

    def _zone(self, store):
        try:
            return store.zone
        except Zone.DoesNotExist:
            return None

    def get_floor(self, store):
        zone = self._zone(store)
        return zone.floor.number if zone else None

    def get_zone(self, store):
        zone = self._zone(store)
        return zone.code if zone else None


class StoreListSerializer(StoreLocationMixin, serializers.ModelSerializer):
    categories = serializers.SlugRelatedField(many=True, read_only=True, slug_field="slug")

    class Meta:
        model = Store
        # search_text is included on purpose: the browser searches this list
        # itself (ARCHITECTURE 5.2) and only has to normalize the query.
        fields = [
            "slug", "name", "logo", "categories", "floor", "zone",
            "opening_hours", "phone", "telegram", "search_text",
        ]


class StorePhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = StorePhoto
        fields = ["image"]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name_uz", "name_ru", "price", "is_available", "image", "updated_at"]


class PromotionSerializer(serializers.ModelSerializer):
    store = serializers.SlugRelatedField(read_only=True, slug_field="slug")

    class Meta:
        model = Promotion
        fields = [
            "id", "store", "title_uz", "title_ru", "conditions_uz", "conditions_ru",
            "banner", "starts_at", "ends_at",
        ]


class StoreDetailSerializer(StoreLocationMixin, serializers.ModelSerializer):
    categories = CategorySerializer(many=True, read_only=True)
    photos = StorePhotoSerializer(many=True, read_only=True)
    # Filled by the view's Prefetch: only visible products and active promotions.
    products = ProductSerializer(source="visible_products", many=True, read_only=True)
    promotions = PromotionSerializer(source="active_promotions", many=True, read_only=True)

    class Meta:
        model = Store
        fields = [
            "slug", "name", "logo", "description_uz", "description_ru", "categories",
            "floor", "zone", "opening_hours", "phone", "telegram",
            "photos", "products", "promotions", "updated_at",
        ]
