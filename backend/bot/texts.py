"""Everything the bot says, in both languages. Wording follows frontend/messages/*.json."""

LANGUAGE_BUTTONS = {"🇺🇿 O'zbekcha": "uz", "🇷🇺 Русский": "ru"}
# Shown before we know the language, so it is in both.
CHOOSE_LANGUAGE = "Tilni tanlang\nВыберите язык"

# Menu buttons: action -> text. A tap arrives as an ordinary message with this text.
MENU = {
    "uz": {
        "map": "🗺 Qavat xaritasi",
        "promotions": "🏷 Aksiyalar",
        "contacts": "📍 Manzil va aloqa",
        "language": "🌐 Til",
    },
    "ru": {
        "map": "🗺 Карта этажа",
        "promotions": "🏷 Акции",
        "contacts": "📍 Адрес и контакты",
        "language": "🌐 Язык",
    },
}

TEXTS = {
    "uz": {
        "welcome": "Legenda Mall botiga xush kelibsiz! Menyudan tanlang.",
        "unknown": "Tushunmadim. Pastdagi menyudan tanlang.",
        "map": "Xaritada do'konni bosing: qayerdaligi ko'rinadi.",
        "promotions": "Amaldagi aksiyalar saytda:",
        "open": "Saytda ochish",
        "hours": "Ish vaqti",
        "no_contacts": "Manzil hali kiritilmagan.",
    },
    "ru": {
        "welcome": "Добро пожаловать в бот Legenda Mall! Выберите в меню.",
        "unknown": "Не понял. Выберите в меню ниже.",
        "map": "Нажмите на магазин на карте: увидите, где он находится.",
        "promotions": "Действующие акции на сайте:",
        "open": "Открыть на сайте",
        "hours": "Время работы",
        "no_contacts": "Адрес ещё не указан.",
    },
}
