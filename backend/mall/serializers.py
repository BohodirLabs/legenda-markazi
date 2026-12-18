"""JSON shapes of the public read API.

Every text comes in both languages (`name_uz`, `name_ru`): the website keeps one
cached copy per page and picks the language itself, so the API needs no ?lang=.
"""

from rest_framework import serializers

from .models import Category, Floor, MallInfo, Zone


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
