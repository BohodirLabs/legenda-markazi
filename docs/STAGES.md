# Rivojlanish bosqichlari (Stages)

> Faza 3, 2026-12-17 da dasturchi tasdiqladi. Muddat: **27-dekabr** (#30). 11 kun × 4 soat = ~44 soat.
> Soatlar taxminiy. Har bosqich oxirida: VERSION + CHANGELOG + `docs_check.py` + git tag.

| Bosqich | Versiya | Kunlar | Soat |
|---|---|---|---|
| Reja va hisoblar (Faza 3 oxiri) | — | 17 | 2 |
| 1. Backend asosi | 0.1.0 | 17–18 | 6 |
| 2. Sayt va sinov deploy | 0.2.0 | 19–20 | 8 |
| 3. Xarita | 0.3.0 | 21–22 | 7 |
| 4. Ijarachi kabineti va aksiyalar | 0.4.0 | 22–23 | 5 |
| 5. Telegram bot | 0.5.0 | 24 | 4 |
| 6. Analitika | 0.6.0 | 25 | 3 |
| Deploy (Faza 5) | 1.0.0 | 26 | 4 |
| Portfolio va topshirish (Faza 6) | — | 27 | 2 |
| Xatolar uchun zaxira | — | — | 3 |

**Zaxira juda kam.** Kechiksak, tartib shunday:
- 22-dekabr oxirida 3-bosqich tugamagan bo'lsa, 6-bosqich soddalashadi: hodisalar yoziladi, hisobot oddiy jadval bo'ladi.
- 25-dekabrdan keyin yangi funksiya boshlanmaydi.
- "Vaqt yetsa" bo'limi faqat hamma bosqich tugagach ochiladi.

Har bosqichda umumiy "tayyor" sharti: ishlaydi va ko'rsatildi · testlar o'tadi · VERSION, CHANGELOG, TODOS yangilandi · git tag · dasturchi 1–2 savolga javob berdi.

## Stage 1 — Backend asosi · 0.1.0
**Holat:** tugadi, 0.1.0 (2026-12-18).
**Maqsad:** demo ma'lumot bazada turadi, admin panelda tahrirlanadi va API orqali o'qiladi.
**Vazifalar:**
- [x] Neon hisobi va `dev` bazasi
- [x] Django loyihasi, `.env` va `.env.example`
- [x] `User` modeli va 4 ta rol (birinchi migratsiyadan oldin)
- [x] Modellar: majmua, qavat, zona, kategoriya, do'kon, rasm, mahsulot, aksiya
- [x] Admin panel
- [x] Transliteratsiya, `search_text`, `pg_trgm` qidiruv
- [x] O'qish API si va `/health`
- [x] `seed_demo` buyrug'i: 1 qavat, 12 ta o'ylab topilgan do'kon (uz/ru)
- [x] GitHub Actions da testlar

**Tayyor:**
- [x] Bitta do'kon lotin, kirill va bitta xato harf bilan yozilganda ham topiladi (test)
- [x] Muddati o'tgan aksiya va yashirilgan do'kon API da chiqmaydi (test)

## Stage 2 — Sayt va sinov deploy · 0.2.0
**Maqsad:** mehmon telefonda do'konni topib, kartochkasini ko'radi.
**Vazifalar:**
- [x] Next.js loyihasi, dizayn ranglari va shriftlari (`docs/design`), uz/ru almashtirish
- [x] Bosh sahifa: avval majmua ko'rinishi, keyin qidiruv, kategoriyalar, aksiyalar, ish vaqti, manzil
- [x] Katalog: kategoriya va qavat filtri, brauzerda qidiruv
- [x] Do'kon sahifasi: rasmlar, mahsulotlar, telefon, Telegram
- [x] Keshlash (1 soatda yangilanadi); yangilash manzili Stage 4 ga ko'chdi ("Saqlanganda sayt keshi yangilanadi")
- [x] Sinov deploy: Render, Vercel, Neon `prod`

**Tayyor:**
- [x] 360 px ekranda ishlaydi, asosiy ma'lumot 2–3 bosishda ochiladi
- [x] Planshet (768 px) va kompyuter (1280 px+) ekranlariga moslashadi: kenglik, ustunlar, menyu tepada (buyurtmachi talabi, 2026-12-19)
- [x] Render uxlab turganda ham sahifalar ochiladi (2026-12-20: 31 daqiqa jimlikdan keyin API 19.9 s da uyg'ondi, sahifalar 0.6–1.8 s da ochildi)
- [x] Transliteratsiya testi Python va TypeScript da bir xil misollar bilan o'tadi

> Nega deploy shunchalik erta? Deploy muammosi oxirgi kuni chiqsa, tuzatishga vaqt qolmaydi. Faza 5 da yakuniy tekshiruv qoladi.

## Stage 3 — Xarita · 0.3.0
**Maqsad:** tanlangan do'kon xaritada aniq ko'rinadi.
**Vazifalar:**
- [x] Demo qavat rejasi (SVG) va zonalar
- [x] Xarita komponenti: qavat tanlash, bosish, zoom
- [x] Qizil belgi + zonani bo'yash, "Keldim" tugmasi
- [x] Katalog va kartochkadan xaritaga o'tish
- [x] Klaviatura bilan tanlash

**Tayyor:**
- [x] Har bir demo do'kon to'g'ri zonani ko'rsatadi (test: frontend/lib/map.test.ts)
- [x] Telefonda bosish va zoom ishlaydi (dasturchi telefonda sinadi, 2026-12-20)

## Stage 4 — Ijarachi kabineti va aksiyalar · 0.4.0
**Maqsad:** ijarachi o'z narxini o'zgartiradi va u saytda darhol chiqadi.
**Vazifalar:**
- [x] Ijarachi faqat o'z do'konini ko'radi va tahrirlaydi
- [x] Audit jurnali: kim, qachon, eski va yangi qiymat
- [x] Kontent-menejer kontentni yashira oladi
- [x] Rasm yuklashda tur va hajm tekshiruvi (JPG, PNG, WebP; 5 MB)
- [ ] Rasmlarni R2 da saqlash — 0.4.0 dan keyinga ko'chirildi (decisions.md 2026-12-24; #31 javobini kutadi)
- [x] Aksiyalar sahifasi va aksiya sahifasi
- [x] Login uchun rate limit (django-axes)
- [x] Saqlanganda sayt keshi yangilanadi

**Tayyor:**
- [x] Ijarachi boshqa do'konni URL ni o'zgartirib ham ocha olmaydi (test: backend/mall/test_tenant.py)
- [x] Narx o'zgarishi jurnalda va bir necha soniyada saytda ko'rinadi (Render uyg'oq paytda) — jonli tekshirildi 2026-12-24

## Stage 5 — Telegram bot · 0.5.0
**Maqsad:** saytga kirmasdan do'kon topish mumkin.
**Vazifalar:**
- [x] Til tanlash va menyu (do'kon topish, xarita, aksiyalar, manzil va aloqa, til)
- [x] Do'kon va kategoriya qidirish, kartochka, "Xaritada ko'rish"
- [x] Aksiyalar, manzil, ish vaqti, aloqa
- [x] Xavfsizlik tekshiruvi alohida sessiyada, 1–3-topilmalar tuzatildi
- [x] Sinov botini jonli ulash (DEPLOY.md 4b)
- [x] Webhook: maxfiy sarlavha, takror xabar himoyasi

**Tayyor:**
- [x] Bot va sayt bir xil ma'lumot beradi — 11 bandli jonli tekshiruv, dasturchi, 2026-12-25
- [x] Bir xil `update_id` ikki marta bajarilmaydi (test: backend/bot/tests.py)

## Stage 6 — Analitika · 0.6.0
**Maqsad:** ma'muriyat nima qidirilayotganini va nima ochilayotganini ko'radi.
**Vazifalar:**
- [ ] Hodisalarni sayt va botdan yozish, rate limit
- [ ] Admin panelda kun/hafta/oy hisoboti: tashriflar, qidiruvlar, kartochkalar, aloqa bosishlar, natijasiz qidiruvlar

**Tayyor:**
- [ ] Analitik hisobotni ko'radi, lekin kontentni o'zgartira olmaydi (test)

## Deploy · 1.0.0 (Faza 5)
- [ ] Xavfsizlik tekshiruvi alohida sessiyada, natijasi yozib qo'yiladi
- [ ] Maxfiylik siyosati sahifasi, sitemap, meta teglar, strukturalangan ma'lumot
- [ ] Mobil Lighthouse Performance ≥ 80
- [ ] `docs/DEPLOY.md`: qayta deploy, rollback, backup rejasi
- [ ] README: jonli havola va skrinshotlar

## Vaqt yetsa (shu tartibda)
1. CSV orqali do'kon importi (F13)
2. Adminlar uchun 2FA (F14)
3. Botda ijarachi rejimi: narx va aksiya (F8)
4. Xaritada marshrut (F15)

Avval marshrut, keyin 2FA qoldiriladi degan tartib (#28) saqlangan. 27-dekabrgacha bu ro'yxat sig'masligi ehtimoli katta.
