"""What the bot answers to an update: the language choice and the main menu.

A handler returns one Bot API method as a dict ({"method": "sendMessage", ...}).
views.py sends it back as the webhook's own answer, so the server needs no bot
token. The bot keeps nothing in memory (Render sleeps): the language is in the
database, and a menu tap is an ordinary message with the button's text.
"""

from django.conf import settings

from mall.models import MallInfo

from .models import BotUser
from .texts import CHOOSE_LANGUAGE, LANGUAGE_BUTTONS, MENU, TEXTS

# Both languages at once: an old keyboard still works after a language change.
ACTIONS = {text: action for menu in MENU.values() for action, text in menu.items()}


def _message(chat_id: int, text: str, keyboard: dict) -> dict:
    # No parse_mode: names from the admin are shown as they are, never as markup.
    return {"method": "sendMessage", "chat_id": chat_id, "text": text, "reply_markup": keyboard}


def _buttons(texts, per_row: int) -> dict:
    texts = list(texts)
    rows = [[{"text": t} for t in texts[i:i + per_row]] for i in range(0, len(texts), per_row)]
    return {"keyboard": rows, "resize_keyboard": True, "is_persistent": True}


def _site_link(language: str, page: str) -> dict:
    url = f"{settings.SITE_URL}/{language}/{page}"
    return {"inline_keyboard": [[{"text": TEXTS[language]["open"], "url": url}]]}


def _contacts(language: str) -> str:
    mall = MallInfo.load()
    if mall is None:
        return TEXTS[language]["no_contacts"]
    # The Russian fields may be empty; then the Uzbek ones are shown, as on the site.
    name = getattr(mall, f"name_{language}") or mall.name_uz
    address = getattr(mall, f"address_{language}") or mall.address_uz
    lines = [name, address, f"{TEXTS[language]['hours']}: {mall.opening_hours}", mall.phone]
    if mall.telegram:
        lines.append(f"@{mall.telegram}")
    return "\n".join(lines)


def handle_update(update: dict) -> dict | None:
    """The answer to one new update, or None when there is nothing to say."""
    message = update.get("message")
    if not isinstance(message, dict):
        return None  # edits, joins, ...: not for the menu
    chat = message.get("chat")
    if not isinstance(chat, dict) or chat.get("type") != "private" or type(chat.get("id")) is not int:
        return None  # stay silent in groups
    chat_id = chat["id"]  # in a private chat this is the user's own id
    text = message.get("text")
    text = text.strip() if isinstance(text, str) else ""  # a photo or a sticker has no text

    if text in LANGUAGE_BUTTONS:
        language = LANGUAGE_BUTTONS[text]
        BotUser.objects.update_or_create(telegram_id=chat_id, defaults={"language": language})
        return _message(chat_id, TEXTS[language]["welcome"], _buttons(MENU[language].values(), 2))

    language = BotUser.objects.filter(telegram_id=chat_id).values_list("language", flat=True).first()
    action = ACTIONS.get(text)
    if language is None or action == "language":
        return _message(chat_id, CHOOSE_LANGUAGE, _buttons(LANGUAGE_BUTTONS, 2))
    if action in ("map", "promotions"):
        return _message(chat_id, TEXTS[language][action], _site_link(language, action))
    if action == "contacts":
        return _message(chat_id, _contacts(language), _buttons(MENU[language].values(), 2))
    is_start = text.split(maxsplit=1)[:1] == ["/start"]
    return _message(chat_id, TEXTS[language]["welcome" if is_start else "unknown"],
                    _buttons(MENU[language].values(), 2))
