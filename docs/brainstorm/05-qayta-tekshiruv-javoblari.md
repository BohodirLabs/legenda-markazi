# 05 — Qayta tekshiruv: ovozli xabarlar va TZ

- **Sana:** 2026-12-15 · **Faza:** 1 ni qayta ko'rib chiqish
- **Manba:** `projects/mall-portal/inputs/transcripts/01–03`, `04-texnik-topshiriq.md`
- **Ishtirokchilar:** dasturchi, AI (mentor)

## Savollar va javoblar
| # | Savol | Dasturchi javobi | AI tushunishi |
|---|---|---|---|
| 1 | Mahsulotlar faqat do'kon kartochkasida ko'rinsinmi? | Yo'q. Avval Legenda Mall ko'rinishi, suratlari, ichki atmosferasi (kontent-menejer qismi), keyin menyu: katalog, kategoriyalar, qidiruv, do'kon sahifasi | Javob bosh sahifa tuzilishi haqida. Mahsulotlar joyi: **ASSUMPTION** do'kon sahifasi |
| 2 | Narx o'zgarsa, admin tasdig'i kerakmi? | Yo'q, ijarachi narxni o'zi o'zgartiradi | Faqat narx tasdiqsiz. Qolgani tasdiqlanadi (**ASSUMPTION**) |
| 3 | Xaritada do'kon qanday ko'rinsin? | Faqat qizil belgi bilan | Qizil belgi asosiy |
| 4 | Sayt matni lotin va ruschami? | Ha, istalgan payt almashtiriladi; kelajakda inglizcha | uz (lotin) / ru, uchinchi tilga tayyor |
| 5 | Vaqt yetmasa nima qoldiriladi? | Marshrut va 2FA; demo variantni ko'rsatish kerak | Avval marshrut, keyin 2FA |

## TZ dan farqlar
- **Narx:** TZ 5-bo'limi hamma o'zgarishni admin tasdig'idan o'tkazadi, biz narxni istisno qildik.
- **Xarita belgisi:** qizil nuqta 1-ovozli xabarda aytilgan. TZ 2 va 3-bo'limlari do'konni **rang bilan ajratish**ni so'raydi. Ochiq: #26.
- **2FA:** TZ 7-bo'limida talab, demo da vaqt yetmasa qoldiriladi.

## Hali ochiq
- Mahsulotlar faqat do'kon sahifasidami (#24).
- Qizil belgi bilan birga zona ham ranglanadimi (#26).

## 2-aylana javoblari (2026-12-15)
| # | Savol | Dasturchi javobi | AI tushunishi |
|---|---|---|---|
| 1 | Mahsulotlar qayerda ko'rinadi? | Har bir ijarachining mahsuloti o'z do'koni sahifasi ichida. Kelajakda: sahifa ichida kategoriyalar, kirganda aksiya mahsulotlari chiqadi | MVP: do'kon sahifasida oddiy ro'yxat. Kategoriya va aksiya birinchi: keyingi bosqich (F19) |
| 2 | Zona ham ranglansinmi? | Ha. Borgandan keyin "tugallandi" yoki "keldim" tugmasi bilan o'chirilsin, keyin do'kon sahifasi ochilsin | Tugma nomi "Keldim" |
| 3 | Yangi mahsulot, aksiya, rasm tasdiqlansinmi? | Yo'q. Kelajakda hamma o'zgarish adminga yozib boriladi | Tasdiq yo'q. Yozib borish MVP dan (**ASSUMPTION**), qulay ko'rish ekrani keyin |

Yuqoridagi "Hali ochiq" ro'yxatidagi #24 va #26 shu bilan yopildi. TZ dan yangi farq: admin tasdig'i umuman yo'q.
