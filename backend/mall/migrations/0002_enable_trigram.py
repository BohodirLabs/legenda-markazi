"""Enable pg_trgm and fill search_text for stores that already exist.

normalize() is imported from app code on purpose: search_text must match what
Store.save() writes. If translit rules change later, add a new migration that
fills search_text again.
"""

from django.contrib.postgres.operations import TrigramExtension
from django.db import migrations


def fill_search_text(apps, schema_editor):
    from mall.translit import normalize

    Store = apps.get_model("mall", "Store")
    for store in Store.objects.all():
        store.search_text = normalize(f"{store.name} {store.keywords}")
        store.save(update_fields=["search_text"])


class Migration(migrations.Migration):

    dependencies = [
        ("mall", "0001_initial"),
    ]

    operations = [
        TrigramExtension(),
        migrations.RunPython(fill_search_text, migrations.RunPython.noop),
    ]
