# 01 — Buyurtmachi ovozli xabarlari tahlili

- **Sana:** 2026-12-13 · **Faza:** 1 (Brainstorm)
- **Manba:** `projects/mall-portal/inputs/transcripts/01–03` (avtomatik transkripsiya)
- **Ishtirokchilar:** Anvar (dasturchi), AI (mentor)

## Kim gapiryapti va kimga
Gapiruvchi savdo markazi **xodimi**, u **rahbariyatga taklif** qilyapti ("taklif qilib qolaman").
Demak bu xabarlar tasdiqlangan talab emas, balki xodimning g'oyalari. Asl qaror qiluvchi
rahbariyat. Shuning uchun "albatta kerak" va "bo'lsa yaxshi" narsalarni ajratish muhim.

## Buyurtmachi nima istaydi (AI ning qisqa talqini)
1. **Imidj sayti:** savdo markazi haqida to'liq ma'lumot va uning "darajasini" (premium) ko'rsatish.
2. **Interaktiv qavat xaritasi:** qavatlar bo'yicha xarita; do'konni bosganda qaysi qavatda
   ekanligi **qizil nuqta** bilan ko'rinadi. Boshqa savdo markazi sayti referens sifatida tilga olingan.
3. **Kategoriyalar bo'yicha do'konlar:** erkaklar, ayollar, bolalar kiyimi, oyoq kiyim, kosmetika...
   Kategoriyani tanlasa do'konlar ro'yxati, do'konni bossa xaritada joyi.
4. **Do'kon kartochkasi:** nima sotadi (masalan, turk mahsulotlari), qisqa ma'lumot,
   bog'lanish: telefon raqami, Telegram bot yoki kanal.
5. **Media:** professional rasmlar, dron videosi (kechasi yonib turgan bino) — kayfiyat berish uchun.
6. **Aksiyalar / yangiliklar bo'limi:** savdo markazi o'zi joylab turadi; chegirmalar va aksiyalar.
7. **Qidiruv:** qulay qidiruv tizimi.
8. **Moslashuvchanlik:** telefon, planshet, kompyuterda ishlashi.
9. **Dizayn:** zamonaviy, minimalistik, ko'zni chalg'itmaydigan, premium, qulay.
10. **Kelajak g'oyalari:** onlayn marketplace (do'kon mahsulotlarini ko'rish, tanlash...);
    do'konlar mahsulot va narxlarni **Telegram bot** orqali o'zlari joylashi.

## Noaniq va qarama-qarshi joylar
| # | Joy | Nega noaniq |
|---|---|---|
| A | Marketplace "kelajakda" deyilgan, lekin Telegram bot orqali mahsulot joylash keyingi xabarda hozirgi funksiya kabi aytilgan | MVP doirasi aniq emas |
| B | "to'lov moslashgan bo'lishi kerak" | Transkripsiya xatosi bo'lishi mumkin: "**to'liq** moslashgan" (responsive) yoki haqiqatan **to'lov** (payment). Kontekst (telefon/planshet/kompyuter) birinchisiga ishora qiladi |
| C | 1-xabar gap o'rtasida qirqilgan ("o'ziga yoqqani tanlab, ...") | Marketplace qanchalik chuqur (savat, buyurtma, yetkazish?) noma'lum |
| D | "Xalqaro standartlarga mos" | Nima nazarda tutilgan: ko'p tillilik (uz/ru/en), accessibility, tezlik, SEO? |
| E | Aksiyalar: "savdo markazi tomonidan" va "qaysidir mahsulotlarga chegirma" | Aksiyalarni kim joylaydi: markaz admini yoki har bir do'kon? |
| F | Minimalizm va ko'p kontent (video, xarita, katalog, aksiyalar) | Bosh sahifada nima birinchi o'rinda turadi? |
| G | Referens sayt nomi yashirilgan | Xarita qanday ko'rinishda bo'lishini bilmaymiz |
| H | Qavatlar soni, do'konlar ro'yxati, byudjet, muddat | Berilmagan → demo ma'lumot kerak |

## Hozircha qarorlar
- Hech qanday texnik qaror yo'q (Faza 1 da stack muhokama qilinmaydi).
- Ochiq savollar `docs/OPEN_QUESTIONS.md` ga yozildi.

## Keyingi qadam
Anvar quyidagi savollarga o'z fikrini beradi (brainstorm 1-aylana), keyin `02-...md` va PRD v0.1.
