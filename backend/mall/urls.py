from django.urls import path

from . import api

app_name = "api"

urlpatterns = [
    path("mall", api.MallInfoView.as_view(), name="mall"),
    path("categories", api.CategoryListView.as_view(), name="categories"),
    path("floors", api.FloorListView.as_view(), name="floors"),
    path("stores", api.StoreListView.as_view(), name="stores"),
    path("stores/<slug:slug>", api.StoreDetailView.as_view(), name="store-detail"),
    path("promotions", api.PromotionListView.as_view(), name="promotions"),
]
