"""Tell the website to refresh its cache after content changes (ARCHITECTURE.md 5.1).

The site keeps a cached copy of every API answer, labelled with tags
(frontend/lib/tags.ts). When a model is saved or deleted, the matching tags go to
POST <REVALIDATE_URL> with the shared REVALIDATE_SECRET. If the call fails, the
save still succeeds: the site refreshes by itself within an hour.

All tags of one admin save (the store, its inlines, its categories) are collected
and sent once, after the database transaction commits, so the site never fetches
data that is not saved yet.
"""

import json
import logging
import threading
import urllib.request

from django.conf import settings
from django.db import transaction

logger = logging.getLogger(__name__)
_pending = threading.local()


def _store_tag(store) -> str:
    return f"store:{store.slug}"


def tags_for(instance) -> set[str]:
    """Which cached pages show this object. Store pages are all tagged "stores" too."""
    from .models import Category, Floor, MallInfo, Product, Promotion, Store, StorePhoto, Zone

    if isinstance(instance, MallInfo):
        return {"mall"}
    if isinstance(instance, Category):
        return {"categories", "stores"}  # the catalog filters and every store page show category names
    if isinstance(instance, (Floor, Zone)):
        return {"floors", "stores"}  # the map, and the floor/zone line of the stores
    if isinstance(instance, Store):
        # The map paints visible stores and the promotions list names them, so both follow a store change.
        return {"stores", _store_tag(instance), "floors", "promotions"}
    try:
        if isinstance(instance, (Product, StorePhoto)):
            return {_store_tag(instance.store)}
        if isinstance(instance, Promotion):
            return {"promotions", _store_tag(instance.store)}
    except Store.DoesNotExist:  # deleted together with its store: the store's own tags cover it
        return {"stores"}
    return set()


def queue(tags: set[str]) -> None:
    """Remember the tags; send them all once the current transaction commits."""
    if not tags or not (settings.REVALIDATE_URL and settings.REVALIDATE_SECRET):
        return
    pending = getattr(_pending, "tags", None)
    if pending is None:
        pending = _pending.tags = set()
    pending.update(tags)
    # Several registrations are fine: the first one sends, the rest find nothing.
    # After a rollback the tags stay here and go out with the next commit: one
    # extra refresh, never a missed one.
    transaction.on_commit(_flush)


def _flush() -> None:
    tags, _pending.tags = getattr(_pending, "tags", None), None
    if tags:
        send(sorted(tags))


def send(tags: list[str]) -> bool:
    request = urllib.request.Request(
        settings.REVALIDATE_URL,
        data=json.dumps({"tags": tags}).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {settings.REVALIDATE_SECRET}"},
        method="POST",
    )
    try:
        # Short timeout: the admin waits for this. A slow site only delays the refresh.
        with urllib.request.urlopen(request, timeout=3) as response:
            return 200 <= response.status < 300
    except Exception as error:  # noqa: BLE001 — a failed refresh must never fail the save
        logger.warning("Site cache refresh failed for %s: %s", tags, error)
        return False


def on_change(sender, instance, **kwargs):
    """post_save / post_delete receiver (connected in apps.py)."""
    if kwargs.get("raw"):  # loaddata: fixtures, not real edits
        return
    queue(tags_for(instance))
