"""Public read-only API views (ARCHITECTURE.md section 4)."""

from django.db.models import Prefetch
from django.http import Http404
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category, Floor, MallInfo, Zone
from .serializers import CategorySerializer, FloorSerializer, MallInfoSerializer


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
