"""POST /telegram/webhook: the only door from Telegram to the bot (ARCHITECTURE.md 5.5)."""

import json
import time
from datetime import timedelta

from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.http import Http404, HttpResponse, JsonResponse
from django.utils import timezone
from django.utils.crypto import constant_time_compare
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from . import handlers
from .models import ProcessedUpdate

MIN_SECRET_LENGTH = 32
MAX_UPDATE_ID = 2**63 - 1  # what the database column can hold
MAX_PER_MINUTE = 30  # messages from one chat; more than a person taps by hand
KEEP_PROCESSED = timedelta(days=2)  # long enough for Telegram's retries
CLEANUP_EVERY = 60 * 60  # seconds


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


def _chat_id(update: dict) -> int | None:
    message = update.get("message")
    chat = message.get("chat") if isinstance(message, dict) else None
    chat_id = chat.get("id") if isinstance(chat, dict) else None
    return chat_id if type(chat_id) is int else None


def _too_many(chat_id: int) -> bool:
    """Count this message; True when the chat is over its limit for this minute.

    By chat, not by IP: every update comes from Telegram's servers. The counter is
    in this process's memory, like the API's limit (render.yaml: one worker).
    """
    key = f"bot-rate:{chat_id}:{int(time.time() // 60)}"
    cache.add(key, 0, timeout=120)
    try:
        return cache.incr(key) > MAX_PER_MINUTE
    except ValueError:  # the cache dropped the key between the two calls
        return False


def _delete_old_updates() -> None:
    """At most once an hour, and at the first message after Render wakes up.

    Render Free has no scheduled jobs, so a message starts the cleanup.
    """
    if cache.add("bot-cleanup", True, timeout=CLEANUP_EVERY):
        ProcessedUpdate.objects.filter(created_at__lt=timezone.now() - KEEP_PROCESSED).delete()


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

    chat_id = _chat_id(update)
    if chat_id is not None and _too_many(chat_id):
        return HttpResponse(status=200)  # dropped; any other status makes Telegram send it again

    # Before the lookup: after a quiet week Telegram picks a random update_id,
    # which must not meet an old row.
    _delete_old_updates()

    # One transaction: if the handler fails, the "processed" row is rolled back
    # too, so Telegram's retry is handled instead of being skipped.
    with transaction.atomic():
        processed, is_new = ProcessedUpdate.objects.get_or_create(update_id=update["update_id"])
        # Ids can repeat for another bot. A saved reply goes only to the chat it was
        # written for; for any other chat this is a new update.
        is_other_chat = processed.reply is not None and processed.reply.get("chat_id") != chat_id
        if is_new or is_other_chat:
            processed.reply = handlers.handle_update(update)
            processed.save(update_fields=["reply"])
    if processed.reply is None:
        return HttpResponse(status=200)
    # Telegram runs the Bot API method it finds in the answer.
    return JsonResponse(processed.reply)
