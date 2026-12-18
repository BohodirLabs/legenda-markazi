"""Public read-only API views (ARCHITECTURE.md section 4).

Only visible content leaves the API: hidden stores and products,
and promotions that are hidden, not started or already ended, never do.
"""

from django.db.models import Prefetch
from django.http import Http404
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category, Floor, MallInfo, Product, Promotion, Store, Zone
from .search import search_stores
from .serializers import (
    CategorySerializer,
    FloorSerializer,
    MallInfoSerializer,
    PromotionSerializer,
    StoreDetailSerializer,
    StoreListSerializer,
)


class MallInfoView(APIView):
    def get(self, request):
        mall = MallInfo.load()
        if mall is None:
            raise Http404("Mall info is not filled in yet.")
        return Response(MallInfoSerializer(mall, context={"request": request}).data)


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class FloorListView(generics.ListAPIView):
    serializer_class = FloorSerializer

    def get_queryset(self):
        # 2 queries for any number of floors and zones (no N+1).
        zones = Zone.objects.select_related("store").order_by("code")
        return Floor.objects.prefetch_related(Prefetch("zones", queryset=zones))


class StoreListView(generics.ListAPIView):
    """GET /api/v1/stores?q=&category=<slug>&floor=<number>

    No pagination: the demo has ~12 stores and the site needs all of them
    for its in-browser search (ARCHITECTURE 5.2).
    """

    serializer_class = StoreListSerializer

    def get_queryset(self):
        params = self.request.query_params
        stores = Store.objects.visible()

        category = params.get("category")
        if category:
            stores = stores.filter(categories__slug=category)

        floor = params.get("floor")
        if floor:
            try:
                stores = stores.filter(zone__floor__number=int(floor))
            except ValueError:
                raise ValidationError({"floor": "Must be a whole number, e.g. 1 or -1."})

        q = params.get("q")
        if q and q.strip():
            stores = search_stores(q, stores)

        return stores.select_related("zone__floor").prefetch_related("categories")


class StoreDetailView(generics.RetrieveAPIView):
    """GET /api/v1/stores/<slug>; a hidden store answers 404 like a missing one."""

    serializer_class = StoreDetailSerializer
    lookup_field = "slug"

    def get_queryset(self):
        return Store.objects.visible().select_related("zone__floor").prefetch_related(
            "categories",
            "photos",
            Prefetch(
                "products",
                queryset=Product.objects.filter(is_hidden=False),
                to_attr="visible_products",
            ),
            Prefetch(
                "promotions",
                queryset=Promotion.objects.active().select_related("store"),
                to_attr="active_promotions",
            ),
        )


class PromotionListView(generics.ListAPIView):
    """GET /api/v1/promotions: only active ones, ending soonest first."""

    serializer_class = PromotionSerializer

    def get_queryset(self):
        return Promotion.objects.active().select_related("store").order_by("ends_at")
