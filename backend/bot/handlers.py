"""What the bot answers to an update: language, menu, store search and store card.

A handler returns one Bot API method as a dict ({"method": "sendMessage", ...}).
views.py sends it back as the webhook's own answer, so the server needs no bot
token. The bot keeps nothing in memory (Render sleeps): the language is in the
database, and a menu tap is an ordinary message with the button's text.
"""

from urllib.parse import quote

from django.conf import settings
from django.utils import timezone

from mall.models import Category, MallInfo, Promotion, Store
from mall.search import search_stores

from .models import BotUser
from .texts import CATEGORY_MARK, CHOOSE_LANGUAGE, LANGUAGE_BUTTONS, MENU, MENU_BUTTONS, STORE_MARK, TEXTS

MAX_RESULTS = 10  # a longer list of search results is no help on a phone

# Both languages at once: an old keyboard still works after a language change.
ACTIONS = {text: action for menu in MENU.values() for action, text in menu.items()}
ACTIONS |= {text: "menu" for text in MENU_BUTTONS.values()}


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


def _name(obj, language: str) -> str:
    # The Russian fields may be empty; then the Uzbek ones are shown, as on the site.
    return getattr(obj, f"name_{language}") or obj.name_uz


def _find(chat_id: int, language: str, text_key: str) -> dict:
    """Ask for a store name, with the categories that have a visible store as buttons."""
    categories = Category.objects.filter(stores__is_hidden=False).distinct()
    buttons = [CATEGORY_MARK + _name(c, language) for c in categories]
    return _message(chat_id, TEXTS[language][text_key], _buttons([*buttons, MENU_BUTTONS[language]], 2))


def _store_list(chat_id: int, language: str, stores: list) -> dict:
    if not stores:
        return _find(chat_id, language, "nothing")
    if len(stores) == 1:
        return _store_card(chat_id, language, stores[0])
    buttons = [STORE_MARK + s.name for s in stores]
    return _message(chat_id, TEXTS[language]["found"], _buttons([*buttons, MENU_BUTTONS[language]], 2))


def _category(chat_id: int, language: str, name: str) -> dict:
    # The button may be in the other language: an old keyboard still works.
    category = next((c for c in Category.objects.all() if name in (c.name_uz, c.name_ru)), None)
    stores = Store.objects.visible().filter(categories=category) if category else []
    return _store_list(chat_id, language, list(stores))


def _store_card(chat_id: int, language: str, store: Store) -> dict:
    t = TEXTS[language]
    mall = MallInfo.load()
    zone = getattr(store, "zone", None)
    lines = [store.name, ", ".join(_name(c, language) for c in store.categories.all())]
    if zone:
        place = (t["floor"].format(floor=zone.floor.number), t["zone"].format(zone=zone.code))
        lines.append("📍 " + ", ".join(place))
    hours = store.opening_hours or (mall.opening_hours if mall else "")
    lines += [f"🕙 {hours}" if hours else "", f"📞 {store.phone}" if store.phone else "",
              f"✈️ @{store.telegram}" if store.telegram else ""]
    for promotion in Promotion.objects.active().filter(store=store).order_by("ends_at"):
        title = getattr(promotion, f"title_{language}") or promotion.title_uz
        date = timezone.localtime(promotion.ends_at).strftime("%d.%m")
        lines.append(f"🏷 {title} ({t['until'].format(date=date)})")

    slug = quote(store.slug, safe="")
    site = f"{settings.SITE_URL}/{language}"
    links = [[{"text": t["show_on_map"], "url": f"{site}/map?store={slug}"}]] if zone else []
    links.append([{"text": t["store_page"], "url": f"{site}/stores/{slug}"}])
    return _message(chat_id, "\n".join(line for line in lines if line), {"inline_keyboard": links})


def _contacts(language: str) -> str:
    mall = MallInfo.load()
    if mall is None:
        return TEXTS[language]["no_contacts"]
    address = getattr(mall, f"address_{language}") or mall.address_uz
    lines = [_name(mall, language), address, f"{TEXTS[language]['hours']}: {mall.opening_hours}", mall.phone]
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
    if action == "find":
        return _find(chat_id, language, "find")
    menu = _buttons(MENU[language].values(), 2)
    if action == "contacts":
        return _message(chat_id, _contacts(language), menu)
    if text.split(maxsplit=1)[:1] == ["/start"]:
        return _message(chat_id, TEXTS[language]["welcome"], menu)
    if action == "menu" or not text or text.startswith("/"):
        return _message(chat_id, TEXTS[language]["menu" if action else "unknown"], menu)

    if text.startswith(CATEGORY_MARK):
        return _category(chat_id, language, text.removeprefix(CATEGORY_MARK))
    if text.startswith(STORE_MARK):
        name = text.removeprefix(STORE_MARK)
        store = Store.objects.visible().filter(name=name).order_by("pk").first()
        if store:
            return _store_card(chat_id, language, store)
        text = name  # renamed or hidden since the button was shown: search instead
    return _store_list(chat_id, language, list(search_stores(text)[:MAX_RESULTS]))
