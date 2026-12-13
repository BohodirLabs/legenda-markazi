# 04 — Buyurtmachi texnik topshirig'i (TZ v1.0) tahlili

- **Sana:** 2026-12-13 · **Faza:** 1 (Brainstorm)
- **Manba:** `projects/mall-portal/inputs/04-texnik-topshiriq.md` (TZ v1.0, 23.11.2026, uz/ru)
- **Ishtirokchilar:** Anvar (dasturchi), AI (mentor)

## Asosiy xulosa
TZ ovozli xabarlarga qaraganda ancha aniq va **rasmiy**: u pudratchilarga yuborilgan hujjat.
Savdo markazi nomi: **«Poytaxt»**, Toshkent. Hujjat "dastlabki" deb belgilangan: do'konlar ro'yxati,
qavat rejalari, brendbuk, byudjet hali tasdiqlanmagan.

## TZ bizning brainstorm qarorlarimiz bilan qayerda to'qnashadi
| Mavzu | Brainstorm (dasturchi qarori) | TZ (buyurtmachi) |
|---|---|---|
| Marketplace | v1 da Telegram bot ichida | MVP da **yo'q**. "Tasdiqlangan iqtisodiyotsiz MVP ga kiritilmasin". 3-bosqich |
| Onlayn to'lov | v1 da (Uzcard, Humo, Apple/Google Pay, Visa, MC) | MVP da **yo'q**. 3-bosqich: Click/Payme, huquqiy va texnik tekshiruvdan keyin |
| Marshrut | v1 (Should) | 2-bosqich: QR orqali "Siz shu yerdasiz" dan do'konga |
| Bot | Marketplace bot | MVP da **ma'lumot boti**: do'kon topish, xarita, aksiyalar, manzil, aloqa, til. Ijarachi uchun avtorizatsiyali rejim |
| Moderatsiya | ASSUMPTION: oldindan moderatsiya yo'q | Ijarachi o'zgarishi **admin tasdig'idan keyin** chiqadi |
| Tillar | uz, ru | uz (**lotin va kirill** bo'yicha qidiruv), ru |

## TZ dagi yangi talablar (brainstormda yo'q edi)
- **Analitika** MVP da: tashriflar, qidiruvlar, kartochka ko'rishlar, aloqa bosishlar; kun/hafta/oy.
- **Rollar:** superadmin, kontent-menejer, ijarachi, analitik. Ijarachi faqat o'z do'konini o'zgartiradi.
- **O'zgarishlar jurnali** (audit log), adminlar uchun **2FA**.
- Aksiyalar muddati o'tsa **avtomatik** yopiladi.
- **CSV/Excel import**, admin qo'llanmasi.
- Xarita: qavat rejasidan **SVG poligonlar**, har zona `store_id` bilan bog'langan; masshtab (zoom).
- Nofunksional: 360 px dan, mobil Lighthouse Performance ≥ 80, 99.5% mavjudlik, kunlik backup.
- Shaxsiy ma'lumot: rozilik, maxfiylik siyosati; telefon va Telegram ID faqat zarur bo'lsa.
- Strategiya: avval 10–15 do'kon va 1 qavatda pilot; kirish, lift, eskalator yonida QR.
- Texnik takliflar: Next.js/React, PostgreSQL, Telegram Bot API webhook, Mini App. Bular Faza 3 da ko'rib chiqiladi.

## TZ javob bergan ochiq savollar
#1, #2, #3, #5, #6, #7, #10 (qisman), #11, #12, #13, #15, #17. Batafsil: `../OPEN_QUESTIONS.md`.

## Hali ochiq
Qavatlar va do'konlar soni, qavat rejalari, brendbuk va rasmlar, byudjet va ishga tushirish sanasi,
kelajakdagi onlayn sotuvda sotuvchi kim (TZ ning o'z ochiq savollari).

## Qaror kutilmoqda (dasturchi)
Marketplace, to'lov va marshrut bo'yicha: TZ ga amal qilamizmi yoki brainstormdagi doirani saqlaymizmi?
AI tavsiyasi: TZ ga amal qilish (bu buyurtmachining yozma so'zi), marshrutni muddat yetsa "Should" sifatida qoldirish.
