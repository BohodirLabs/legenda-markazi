# Arxitektura

> Faza 3, 2026-12-17. Asos: `RESEARCH.md`, `PRD.md` v0.4. Har bir muhim tanlovning sababi `decisions.md` da.
> Bu **reja**: kod hali yozilmagan. Kod boshqacha chiqsa, shu fayl yangilanadi.

## 1. Umumiy ko'rinish

```mermaid
flowchart LR
  V[Xaridor brauzeri] --> N[Next.js sayt<br/>Vercel]
  T[Telegram] -- webhook --> D
  I[Ijarachi va adminlar] --> D[Django: API, admin, bot<br/>Render Free]
  N -- JSON API --> D
  V -- analitika hodisalari --> D
  D -- "ma'lumot o'zgardi" --> N
  D --> P[(PostgreSQL<br/>Neon)]
  D -- rasm yuklash --> R[(Rasmlar<br/>Cloudflare R2)]
  V -- rasm o'qish --> R
```

Uchta qism, bitta baza:
- **Django** ma'lumotning yagona egasi: API, admin panel, ijarachi kabineti va bot shu yerda.
- **Next.js** faqat ommaviy sayt. Bazaga o'zi ulanmaydi, hammasini API dan oladi.
- **Bot** Django ichida, shuning uchun sayt bilan bir xil bazadan foydalanadi (TZ 3).

## 2. Stack

| Qatlam | Texnologiya | Nega |
|---|---|---|
| Frontend | Next.js 16, React 19, TypeScript, Tailwind CSS 4 | SEO uchun serverda render; dasturchi React ni o'rganadi |
| Tarjima (uz/ru) | Next.js ning o'zi: `app/[locale]`, `next/root-params`, `messages/*.json` (2026-12-18 da next-intl o'rniga, decisions.md), manzillar `/uz/...` va `/ru/...` | Har til o'z manziliga ega, SEO uchun yaxshi |
| Xarita | O'z SVG komponentimiz + react-zoom-pan-pinch | TZ "SVG zonalar" deydi; zoom tayyor kutubxonadan |
| Backend | Python 3.14, Django 5.2 LTS, Django REST Framework | Dasturchi Django ni biladi; LTS uzoq qo'llanadi |
| Bot | Telegram Bot API (kutubxonasiz), webhook | Django bilan bitta loyiha, sync; yangi bog'liqlik yo'q (decisions.md 2026-12-25) |
| Database | PostgreSQL (Neon Free), `pg_trgm` | Xato yozilgan so'zni ham topadi |
| Rasmlar | Cloudflare R2 + django-storages | 10 GB bepul; Render da doimiy disk yo'q |
| Auth | Django session (admin va kabinet), django-axes | Parol terib topishga urinishni cheklaydi |
| Hosting | Vercel Hobby + Render Free | $0 |
| Testlar | Django test runner, Vitest; GitHub Actions | Har push da avtomatik tekshiruv |

**Lokal ishlash:** Docker va PostgreSQL o'rnatish shart emas. Neon da ikkita alohida baza bo'ladi: `dev` va `prod`
(TZ 6: test va ishlab turgan muhit alohida). Bot lokal da testlar bilan tekshiriladi; jonli sinov alohida test bot bilan (DEPLOY.md 4b).

## 3. Ma'lumotlar modeli

```mermaid
erDiagram
  FLOOR ||--o{ ZONE : "bor"
  ZONE |o--o| STORE : "joylashgan"
  CATEGORY }o--o{ STORE : "guruhlaydi"
  STORE ||--o{ STORE_PHOTO : ""
  STORE ||--o{ PRODUCT : ""
  STORE ||--o{ PROMOTION : ""
  STORE |o--o{ USER : "ijarachilari"
  USER ||--o{ AUDIT_LOG : "yozadi"
```

| Jadval | Asosiy maydonlar |
|---|---|
| `User` | Django `AbstractUser` + `store` (faqat ijarachida), `telegram_id`. Rol Django Groups orqali: superadmin, content_manager, tenant, analyst |
| `MallInfo` | bitta qator: nom, manzil, ish vaqti, telefon, Telegram, hero rasm/video |
| `Floor` | raqam, nom, `width`, `height` (SVG `viewBox`) |
| `Zone` | qavat, kod, `svg_path`, belgi nuqtasi `x`/`y`, do'kon (bo'sh bo'lishi mumkin) |
| `Category` | nom, `slug`, tartib |
| `Store` | nom, `slug`, tavsif, kalit so'zlar, ish vaqti, telefon, Telegram, logo, `search_text`, `is_hidden` |
| `StorePhoto` | do'kon, rasm, tartib |
| `Product` | do'kon, nom, narx (so'm, butun son), mavjudlik, rasm, `is_hidden` |
| `Promotion` | do'kon, sarlavha, shart, banner, `starts_at`, `ends_at`, `is_hidden` |
| `AuditLog` | kim, qachon, qaysi ob'ekt va maydon, eski qiymat, yangi qiymat |
| `Event` | tur (`page_view`, `search`, `store_view`, `contact_click`, `promo_view`), do'kon, qidiruv matni, manba (sayt/bot), tasodifiy sessiya ID, vaqt |
| `BotUser` | Telegram ID, til |
| `ProcessedUpdate` | Telegram `update_id` (takror kelgan xabarni ikki marta bajarmaslik uchun), yuborilgan javob, vaqt; 2 kundan keyin o'chiriladi |

Qoidalar:
- **Til:** tarjima qilinadigan maydonlar `_uz` va `_ru` juft ustunlar. Ingliz tili keyin `_en` ustunlari bilan qo'shiladi (#27).
- **Aksiya muddati:** "faol" degan belgi saqlanmaydi. Har so'rovda `starts_at <= hozir < ends_at` tekshiriladi, shuning uchun uni yopadigan alohida dastur kerak emas. Vaqt zonasi: Asia/Tashkent.
- **Yashirish:** admin `is_hidden` ni yoqadi; yozuv o'chmaydi.

## 4. API

| Manzil | Nima beradi |
|---|---|
| `GET /api/v1/mall` | Majmua ma'lumoti |
| `GET /api/v1/categories`, `/floors` | Kategoriyalar; qavatlar va zonalar |
| `GET /api/v1/stores?category=&floor=&q=` | Do'konlar ro'yxati, filtr va qidiruv |
| `GET /api/v1/stores/<slug>` | Kartochka: rasmlar, mahsulotlar, aksiyalar |
| `GET /api/v1/promotions` | Faqat amaldagi aksiyalar |
| `POST /api/v1/events` | Analitika hodisasi (rate limit bilan) |
| `POST /telegram/webhook` | Telegram xabarlari (maxfiy sarlavha bilan) |
| `GET /health` | 200 va versiya |

API faqat o'qish uchun ochiq (hodisalardan tashqari). Barcha tahrirlash admin panel orqali.

## 5. Asosiy oqimlar

### 5.1 Server uxlasa ham sayt ochiladi
Render 15 daqiqa so'rov bo'lmasa uxlaydi va ~1 daqiqada uyg'onadi. Sayt har safar API ni kutsa, mehmon bo'sh sahifa ko'radi. Yechim:
1. Next.js tayyor sahifani **keshda** saqlaydi va mehmonga shu nusxani darhol beradi.
2. Ijarachi narxni saqlasa, Django Next.js ga maxfiy kalit bilan "shu do'kon o'zgardi" deb xabar beradi. Next.js keshni yangilaydi.
3. Xabar yetib bormasa, kesh baribir 1 soatda yangilanadi.
4. Aksiya muddati kesh yangilanmasdan tugashi mumkin, shuning uchun brauzer ham `ends_at` ni tekshiradi.

### 5.2 Qidiruv
1. Do'kon saqlanganda Django nom va kalit so'zlarni lotin, kichik harfga o'girib `search_text` ga yozadi ("Адидас" → "adidas").
2. Saytda do'konlar ro'yxati (10–15 ta) allaqachon yuklangan, shuning uchun qidiruv **brauzerda** darhol ishlaydi, server uxlagan bo'lsa ham.
3. Brauzer topa olmasa (masalan "adidaz"), `?q=` orqali serverdagi `pg_trgm` so'raladi. Bot ham shu server qidiruvidan foydalanadi.
4. Transliteratsiya ikki joyda (Python va TypeScript). Ular farq qilib qolmasligi uchun ikkala test **bitta umumiy** misollar faylini o'qiydi.

### 5.3 Xarita
Katalog yoki qidiruv → "Xaritada ko'rish" → `/uz/map?store=<slug>` → kerakli qavat ochiladi, zona bo'yaladi va qizil belgi chiqadi →
"Keldim" → ajratish o'chadi, do'kon sahifasi ochiladi (#26). Botdagi tugma ham shu manzilni ochadi.

### 5.4 Ijarachi kabineti
Login → Django admin → faqat o'z do'koni, mahsuloti va aksiyasi ko'rinadi → saqlash → `AuditLog` ga yoziladi → kesh yangilanadi → saytda chiqadi.
Cheklov serverda (`get_queryset` va ruxsat tekshiruvi), faqat menyuni yashirish bilan emas.

### 5.5 Bot
Telegram → webhook → maxfiy sarlavha tekshiriladi → `update_id` oldin kelganmi → Django javobni webhook javobining o'zida qaytaradi (bot tokeni serverda kerak emas) va uni `ProcessedUpdate` da saqlaydi: xabar qayta kelsa, ish takrorlanmaydi, javob takrorlanadi (faqat o'sha chatga).
Bitta chatdan daqiqada 30 tagacha xabar qabul qilinadi, ortig'i bazaga yetmasdan tashlanadi. 2 kundan eski `ProcessedUpdate` yozuvlari soatiga ko'pi bilan bir marta, kelgan xabar bilan birga o'chiriladi.
Bot holatni xotirada saqlamaydi, chunki server uxlasa xotira tozalanadi: til bazada, qolgani tugma ma'lumotida.
Ijarachi rejimi (narx va aksiya yangilash) keyin, vaqt yetsa.

## 6. Xavfsizlik
- Kalitlar faqat `.env` da va hosting sozlamalarida. `NEXT_PUBLIC_` bilan boshlanadigan o'zgaruvchiga maxfiy narsa yozilmaydi.
- Rate limit: login (django-axes), `/events`, qidiruv (DRF throttling). Render proxy orqasida haqiqiy IP to'g'ri olinishi tekshiriladi.
- `svg_path` faqat SVG path belgilarini qabul qiladi; matnlar HTML sifatida chiqarilmaydi (XSS dan himoya).
- Rasm: turi va hajmi serverda tekshiriladi.
- CORS faqat sayt manziliga ochiq.
- Analitikada ism, telefon yoki IP saqlanmaydi.
- 2FA (django-otp): Should. Haqiqiy foydalanuvchi bo'lsa, shart (#28).
- Login, ijarachi ruxsatlari va ochiq endpointlar deploydan oldin alohida sessiyada tekshiriladi (`/security-review`).

## 7. Papkalar tuzilmasi

```text
backend/
  config/        sozlamalar, urls
  accounts/      User, rollar
  mall/          do'kon, qavat, zona, mahsulot, aksiya, qidiruv, API
  audit/         AuditLog
  analytics/     Event, hisobot
  bot/           webhook, handlerlar
frontend/
  app/[locale]/  sahifalar
  components/    xarita, kartochka, qidiruv
  lib/           API, transliteratsiya, i18n
  proxy.ts       "/" ni /uz yoki /ru ga yo'naltiradi
  messages/      uz.json, ru.json
shared/
  translit-cases.json   ikkala test uchun umumiy misollar
```

## 8. Ma'lum cheklovlar
- Uxlagan serverda botning birinchi javobi va admin panelning ochilishi ~1 daqiqa kechikadi. Demo oldidan `/health` ni ochib uyg'otamiz.
- Render Free da shell yo'q: migratsiya build buyrug'ida bajariladi (`backend/build.sh`), birinchi superadmin lokal kompyuterdan `prod` bazaga ulanib yaratiladi. Qadamlar: [DEPLOY.md](DEPLOY.md).
- `r2.dev` manzili faqat demo uchun; haqiqiy loyihada o'z domeni kerak. R2 karta so'rasa, rasm saqlash joyi qayta tanlanadi (#31).
- Uxlagan paytda yuborilgan ba'zi analitika hodisalari yo'qolishi mumkin.
- Vercel Hobby faqat notijorat. Haqiqiy buyurtmachi uchun pullik hosting va O'zbekistondagi baza masalasi bor (#21).
