"""Fill the database with the invented demo mall: 1 floor, 12 stores (uz/ru).

    python manage.py seed_demo
    python manage.py seed_demo --if-empty   # used on every Render deploy


Safe to run again: rows are found by slug / code and updated, so it never
creates duplicates. Products and promotions of the demo stores are recreated.
Mall info is created only if missing, so edits made in the admin survive.
All names, phones and texts are invented (OPEN_QUESTIONS #4, #9, #22).
"""

from datetime import timedelta

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from mall.models import Category, Floor, MallInfo, Product, Promotion, Store, Zone

CATEGORIES = [
    # slug, uz, ru
    ("clothes", "Kiyim", "Одежда"),
    ("shoes", "Oyoq kiyim", "Обувь"),
    ("accessories", "Sumka va aksessuar", "Сумки и аксессуары"),
    ("beauty", "Parfyumeriya va kosmetika", "Парфюмерия и косметика"),
    ("kids", "Bolalar uchun", "Для детей"),
    ("electronics", "Elektronika", "Электроника"),
    ("home", "Uy uchun", "Для дома"),
    ("food", "Kafe va shirinliklar", "Кафе и сладости"),
]

# slug, name, categories, keywords, description uz, description ru, products [(uz, ru, price)]
STORES = [
    ("atelier-nur", "Atelier Nur", ["clothes"], "ayollar kiyimi palto ko'ylak",
     "Ayollar uchun palto, ko'ylak va kundalik kiyimlar.",
     "Пальто, платья и повседневная одежда для женщин.",
     [("Kashemir palto", "Кашемировое пальто", 2_400_000), ("Ipak ko'ylak", "Шёлковое платье", 890_000)]),
    ("passo", "Passo", ["shoes"], "krossovka tufli etik",
     "Erkaklar va ayollar uchun poyabzal.",
     "Обувь для мужчин и женщин.",
     [("Teri tufli", "Кожаные туфли", 650_000), ("Krossovka", "Кроссовки", 520_000)]),
    ("maison-lune", "Maison Lune", ["accessories"], "sumka hamyon kamar",
     "Sumkalar, hamyonlar va kamarlar.",
     "Сумки, кошельки и ремни.",
     [("Teri sumka", "Кожаная сумка", 1_150_000), ("Hamyon", "Кошелёк", 280_000)]),
    ("nota", "Nota", ["beauty"], "atir parfyum kosmetika",
     "Atirlar va kosmetika.",
     "Парфюмерия и косметика.",
     [("Atir, 50 ml", "Парфюм, 50 мл", 760_000), ("Qo'l kremi", "Крем для рук", 85_000)]),
    ("bolajon", "Bolajon", ["kids", "clothes"], "bolalar kiyimi o'yinchoq",
     "0 yoshdan 12 yoshgacha bolalar kiyimi.",
     "Детская одежда от 0 до 12 лет.",
     [("Bolalar kurtkasi", "Детская куртка", 420_000), ("Paypoq, 3 juft", "Носки, 3 пары", 45_000)]),
    ("optika-2020", "Optika 20/20", ["accessories"], "ko'zoynak linza ochki",
     "Ko'zoynaklar, linzalar va ko'z tekshiruvi.",
     "Очки, линзы и проверка зрения.",
     [("Quyosh ko'zoynagi", "Солнцезащитные очки", 390_000), ("Linza, 1 oy", "Линзы, 1 месяц", 120_000)]),
    ("volta", "Volta", ["electronics"], "telefon quloqchin noutbuk zaryadlovchi",
     "Telefonlar, quloqchinlar va aksessuarlar.",
     "Телефоны, наушники и аксессуары.",
     [("Simsiz quloqchin", "Беспроводные наушники", 690_000), ("Zaryadlovchi", "Зарядное устройство", 150_000)]),
    ("sahifa", "Sahifa", ["kids", "home"], "kitob daftar kanselyariya",
     "Kitoblar va kanselyariya.",
     "Книги и канцтовары.",
     [("Bolalar kitobi", "Детская книга", 75_000), ("Daftar", "Тетрадь", 18_000)]),
    ("yugur-sport", "Yugur Sport", ["shoes", "clothes"], "sport kiyim futbolka krossovka",
     "Sport kiyimlari va poyabzallari.",
     "Спортивная одежда и обувь.",
     [("Yugurish krossovkasi", "Беговые кроссовки", 780_000), ("Sport futbolka", "Спортивная футболка", 160_000)]),
    ("bezak-home", "Bezak Home", ["home"], "idish parda yostiq dekor",
     "Uy uchun idishlar va bezaklar.",
     "Посуда и декор для дома.",
     [("Choy servizi", "Чайный сервиз", 540_000), ("Yostiq", "Подушка", 130_000)]),
    ("asal-desert", "Asal Desert", ["food"], "tort shirinlik qahva kafe",
     "Tortlar, shirinliklar va qahva.",
     "Торты, десерты и кофе.",
     [("Medovik", "Медовик", 38_000), ("Kapuchino", "Капучино", 28_000)]),
    ("lagan", "Lagan", ["food"], "osh milliy taom restoran",
     "Milliy taomlar: osh, lag'mon, somsa.",
     "Национальная кухня: плов, лагман, самса.",
     [("Osh", "Плов", 45_000), ("Lag'mon", "Лагман", 40_000)]),
]

FLOOR_WIDTH, FLOOR_HEIGHT = 1000, 600
SHOP_WIDTH, SHOP_HEIGHT = 145, 180


def zone_shape(index):
    """Two rows of 6 shops with a corridor between them. Returns code, path, marker."""
    row, col = divmod(index, 6)
    x = 40 + col * 155
    y = 40 if row == 0 else 380
    code = f"{'AB'[row]}-{col + 1}"
    path = f"M{x} {y} H{x + SHOP_WIDTH} V{y + SHOP_HEIGHT} H{x} Z"
    return code, path, x + SHOP_WIDTH / 2, y + SHOP_HEIGHT / 2


class Command(BaseCommand):
    help = "Create or update the invented demo mall (1 floor, 12 stores)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--if-empty", action="store_true",
            help="Do nothing if any store exists (keeps edits made in the admin).",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options["if_empty"] and Store.objects.exists():
            self.stdout.write("Stores already exist; demo data not loaded.")
            return
        now = timezone.now()

        if MallInfo.load() is None:
            MallInfo(
                name_uz="Legenda Mall",
                name_ru="Легенда Молл",
                address_uz="Toshkent sh., demo manzil",
                address_ru="г. Ташкент, демо-адрес",
                opening_hours="10:00–22:00",
                phone="+998 71 000 00 00",
            ).save()

        categories = {}
        for order, (slug, name_uz, name_ru) in enumerate(CATEGORIES):
            categories[slug], _ = Category.objects.update_or_create(
                slug=slug, defaults={"name_uz": name_uz, "name_ru": name_ru, "order": order}
            )

        floor, _ = Floor.objects.update_or_create(
            number=1,
            defaults={"name_uz": "1-qavat", "name_ru": "1 этаж",
                      "width": FLOOR_WIDTH, "height": FLOOR_HEIGHT},
        )

        for index, (slug, name, cats, keywords, desc_uz, desc_ru, products) in enumerate(STORES):
            store, _ = Store.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "keywords": keywords,
                    "description_uz": desc_uz,
                    "description_ru": desc_ru,
                    "phone": f"+998 71 000 00 {index + 1:02d}",
                    "is_hidden": False,
                },
            )
            store.categories.set([categories[c] for c in cats])

            code, path, marker_x, marker_y = zone_shape(index)
            # A zone holds one store: free this zone, then link it to this store.
            Zone.objects.filter(store=store).exclude(floor=floor, code=code).update(store=None)
            Zone.objects.update_or_create(
                floor=floor,
                code=code,
                defaults={"svg_path": path, "marker_x": marker_x,
                          "marker_y": marker_y, "store": store},
            )

            store.products.all().delete()
            Product.objects.bulk_create(
                Product(store=store, name_uz=uz, name_ru=ru, price=price)
                for uz, ru, price in products
            )

        # Three promotions: one active, one ended and one upcoming, so the
        # "only active promotions" rule can be seen in the API.
        day = timedelta(days=1)
        demo_promotions = [
            ("atelier-nur", "Qishki kolleksiyaga 20% chegirma", "Скидка 20% на зимнюю коллекцию",
             now - 2 * day, now + 14 * day),
            ("passo", "Ikkinchi juftga 50% chegirma", "Скидка 50% на вторую пару",
             now - 30 * day, now - day),
            ("asal-desert", "Yangi yil tortlari uchun buyurtma", "Предзаказ новогодних тортов",
             now + 3 * day, now + 20 * day),
        ]
        Promotion.objects.filter(store__slug__in=[s[0] for s in STORES]).delete()
        for slug, title_uz, title_ru, starts_at, ends_at in demo_promotions:
            Promotion.objects.create(
                store=Store.objects.get(slug=slug), title_uz=title_uz, title_ru=title_ru,
                starts_at=starts_at, ends_at=ends_at,
            )

        self.stdout.write(self.style.SUCCESS(
            f"Demo mall ready: {len(CATEGORIES)} categories, 1 floor, "
            f"{len(STORES)} stores, {len(demo_promotions)} promotions."
        ))
