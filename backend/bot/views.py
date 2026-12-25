"""POST /telegram/webhook: the only door from Telegram to the bot (ARCHITECTURE.md 5.5)."""

import json

from django.conf import settings
from django.db import transaction
from django.http import Http404, HttpResponse, JsonResponse
from django.utils.crypto import constant_time_compare
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from . import handlers
from .models import ProcessedUpdate

MIN_SECRET_LENGTH = 32
MAX_UPDATE_ID = 2**63 - 1  # what the database column can hold


def _parse_update(body: bytes) -> dict | None:
    try:
        update = json.loads(body)
    except (ValueError, RecursionError):
        return None
    update_id = update.get("update_id") if isinstance(update, dict) else None
    # type(), not isinstance(): True is an int in Python.
    if type(update_id) is not int or not 0 <= update_id <= MAX_UPDATE_ID:
        return None
    return update


@csrf_exempt  # Telegram has no CSRF cookie; the secret header proves the sender
@require_POST
def webhook(request):
    secret = settings.TELEGRAM_WEBHOOK_SECRET
    if len(secret) < MIN_SECRET_LENGTH:
        raise Http404  # the bot is not set up here
    if not constant_time_compare(request.headers.get("X-Telegram-Bot-Api-Secret-Token", ""), secret):
        return HttpResponse(status=403)

    update = _parse_update(request.body)
    if update is None:
        return HttpResponse(status=400)

    # One transaction: if the handler fails, the "processed" row is rolled back
    # too, so Telegram's retry is handled instead of being skipped.
    with transaction.atomic():
        processed, is_new = ProcessedUpdate.objects.get_or_create(update_id=update["update_id"])
        if is_new:
            processed.reply = handlers.handle_update(update)
            processed.save(update_fields=["reply"])
    if processed.reply is None:
        return HttpResponse(status=200)
    # Telegram runs the Bot API method it finds in the answer.
    return JsonResponse(processed.reply)
