"""Everything the bot says, in both languages. Wording follows frontend/messages/*.json."""

LANGUAGE_BUTTONS = {"🇺🇿 O'zbekcha": "uz", "🇷🇺 Русский": "ru"}
# Shown before we know the language, so it is in both.
CHOOSE_LANGUAGE = "Tilni tanlang\nВыберите язык"

# Menu buttons: action -> text. A tap arrives as an ordinary message with this text.
MENU = {
    "uz": {
        "find": "🔎 Do'kon topish",
        "map": "🗺 Qavat xaritasi",
        "promotions": "🏷 Aksiyalar",
        "contacts": "📍 Manzil va aloqa",
        "language": "🌐 Til",
    },
    "ru": {
        "find": "🔎 Найти магазин",
        "map": "🗺 Карта этажа",
        "promotions": "🏷 Акции",
        "contacts": "📍 Адрес и контакты",
        "language": "🌐 Язык",
    },
}

# Back to the main menu from the store search.
MENU_BUTTONS = {"uz": "⬅️ Menyu", "ru": "⬅️ Меню"}
# First sign of a tapped category or store, so a tap is never mixed up with typed words.
CATEGORY_MARK = "📂 "
STORE_MARK = "🏬 "

TEXTS = {
    "uz": {
        "welcome": "Legenda Mall botiga xush kelibsiz! Menyudan tanlang.",
        "menu": "Menyudan tanlang yoki do'kon nomini yozing.",
        "unknown": "Tushunmadim. Menyudan tanlang yoki do'kon nomini yozing.",
        "find": "Do'kon nomini yozing (lotin yoki kirill) yoki kategoriyani tanlang.",
        "found": "Do'konni tanlang:",
        "nothing": "Hech narsa topilmadi. Boshqacha yozib ko'ring yoki kategoriyani tanlang.",
        "floor": "{floor}-qavat",
        "zone": "{zone} zona",
        "until": "{date} gacha",
        "show_on_map": "Xaritada ko'rish",
        "store_page": "Narxlar va suratlar",
        "map": "Xaritada do'konni bosing: qayerdaligi ko'rinadi.",
        "promotions": "Amaldagi aksiyalar saytda:",
        "open": "Saytda ochish",
        "hours": "Ish vaqti",
        "no_contacts": "Manzil hali kiritilmagan.",
    },
    "ru": {
        "welcome": "Добро пожаловать в бот Legenda Mall! Выберите в меню.",
        "menu": "Выберите в меню или напишите название магазина.",
        "unknown": "Не понял. Выберите в меню или напишите название магазина.",
        "find": "Напишите название магазина (латиницей или кириллицей) или выберите категорию.",
        "found": "Выберите магазин:",
        "nothing": "Ничего не найдено. Напишите иначе или выберите категорию.",
        "floor": "{floor} этаж",
        "zone": "зона {zone}",
        "until": "до {date}",
        "show_on_map": "Показать на карте",
        "store_page": "Цены и фото",
        "map": "Нажмите на магазин на карте: увидите, где он находится.",
        "promotions": "Действующие акции на сайте:",
        "open": "Открыть на сайте",
        "hours": "Время работы",
        "no_contacts": "Адрес ещё не указан.",
    },
}
