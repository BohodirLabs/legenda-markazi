"""Store search used by the API (?q=) and the Telegram bot.

1. The query is normalized the same way as Store.search_text (translit.py),
   so Latin, Cyrillic and mixed case all match.
2. An exact substring match always counts ("adi" finds "adidas").
3. Otherwise pg_trgm word similarity finds near matches with typos
   ("adidaz" finds "adidas").
Results: best match first.
"""

from django.contrib.postgres.search import TrigramWordSimilarity
from django.db.models import Case, FloatField, Q, Value, When

from .models import Store
from .translit import normalize

# 0.0 = anything matches, 1.0 = only exact words. 0.4 accepts one wrong
# letter in a 5-6 letter word but rejects unrelated words (tested).
MIN_SIMILARITY = 0.4
MAX_QUERY_LENGTH = 100


def search_stores(query: str, queryset=None):
    queryset = Store.objects.visible() if queryset is None else queryset
    q = normalize((query or "")[:MAX_QUERY_LENGTH])
    if not q:
        return queryset.none()
    return (
        queryset.annotate(similarity=TrigramWordSimilarity(q, "search_text"))
        .annotate(
            rank=Case(
                When(search_text__contains=q, then=Value(1.0)),
                default="similarity",
                output_field=FloatField(),
            )
        )
        .filter(Q(search_text__contains=q) | Q(similarity__gte=MIN_SIMILARITY))
        .order_by("-rank", "name")
    )
