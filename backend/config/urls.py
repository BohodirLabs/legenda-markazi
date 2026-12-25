from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from bot.views import webhook

from .views import health

admin.site.site_header = "Legenda Mall — admin"
admin.site.site_title = "Legenda Mall"
admin.site.index_title = "Boshqaruv"

urlpatterns = [
    path("health", health, name="health"),
    path("api/v1/", include("mall.urls")),
    path("telegram/webhook", webhook, name="telegram-webhook"),
    path("admin/", admin.site.urls),
]

# Serve uploaded images locally only; production uses Cloudflare R2 (Stage 4).
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
