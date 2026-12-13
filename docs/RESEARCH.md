# Research

> Faza 2. Har bir fakt manba havolasi va tekshirilgan sana bilan. Faktlar va fikrlar alohida.
> Asos: `docs/PRD.md` v0.2 (TZ MVP + marshrut "Should"), TZ v1.0 (`projects/mall-portal/inputs/04-texnik-topshiriq.md`).

- **Sana:** 2026-12-13
- **Usul:** web search (ingliz, rus, o'zbek so'rovlar) + rasmiy hujjat sahifalarini o'qish. Narx va limitlar
  faqat rasmiy sahifalardan olindi (blog maqolalari faqat yo'naltirish uchun). Qanday qidirilgani 6-bo'limda.
- **Belgilar:** **Fakt** = manbada yozilgan. **Fikr** = AI xulosasi, tekshirilmagan.

## 1. O'xshash loyihalar

| # | Loyiha | Havola | Nimasi yaxshi (fakt) | Nimasi yomon / bizga saboq |
|---|---|---|---|---|
| 1 | Tashkent City Mall (Toshkent) | [tcmall.uz](https://tcmall.uz) | RU/EN/UZ til almashtirish; menyuda xarita (`/scheme`), parking, "qanday borish", qidiruv; katalog kategoriyalari: xaridlar, ovqat, ko'ngilochar, xizmatlar; bosh sahifada ish vaqti va aloqa telefonlari | Bosh sahifada aksiyalar va Telegram havolasi topilmadi; qidiruv alohida sahifada. **Fikr:** bizning yutug'imiz — bosh sahifadagi qidiruv + aksiyalar + bot (TZ F1, F7) |
| 2 | Mall of the Emirates (Dubay) | [Find a store](https://malloftheemirates.com/en/find-a-store/specialty) | 433 do'kon; A–Z indeks, saralash, filtr tugmasi, "Trending" karusel; EN/AR versiya | Katalog sahifasida qidiruv qutisi va xarita yo'q, xarita alohida "Mall Map" sahifasida; ro'yxatda faqat nom. **Fikr:** TZ talab qiladigan "natija xaritaga bog'langan" (F2) bundan yaxshiroq bo'ladi |
| 3 | The Dubai Mall (Mappedin bilan) | [Mappedin case study](https://www.mappedin.com/blog/company/customer-examples/navigating-5m-sqft-of-premium-retail-space-at-the-dubai-mall/) | Saytdagi 3D xarita va marshrut Mappedin Web SDK da; ilovada beacon orqali joylashuv (soniyasiga 2 marta); 1 200 do'kon; 2,8 mln+ wayfinding sessiya; "journeys completed" analitikasi | Tijoriy SaaS, katta byudjet va beacon uskunalari. **Fikr:** "qidirdi → yo'l oldi → yetib keldi" metrikasi bizning KPI larga (TZ 2-bo'lim) yaxshi g'oya |
| 4 | Westfield ilovasi (Avstraliya) | [In-app navigation](https://www.westfield.com.au/geelong/news/4XbDNVb7yToayadJaKVGIP/in-app-map) | Do'konni tanlash → DIRECTIONS → boshlang'ich nuqtani tanlash → START; hojatxona, bankomat, ona-bola xonasini topish; nogironlar uchun marshrut (lift, pandus) | Navigatsiya faqat mobil ilovada. **Fikr:** "boshlang'ich nuqtani foydalanuvchi tanlaydi" bizning F15 ASSUMPTION bilan bir xil, bu tasdiq |
| 5 | Yandex Xaritalar tashkilot kartochkasi (masalan, Mega) | [Yandex Maps](https://yandex.com.tr/maps/org/mega/1019030627/inside/) | Ichidagi tashkilotlar ro'yxati, kategoriyalar, reytinglar, qulayliklar (bankomat, hojatxona, bolalar maydonchasi) | O'qilgan sahifada qavat va do'kon joyi ko'rsatilmagan. **Fikr:** xaridor ko'pincha Yandex dan keladi; saytimiz manzil uchun Yandex/Google havolasini berishi kerak |
| 6 | Mappedin / Mapsted (indoor xarita platformalari) | [Mappedin pricing](https://mappedin.com/pricing), [Mapsted vs Mappedin](https://mapsted.com/vs/mappedin) | Mappedin: narx bino maydoniga qarab (kv. m), oylik/yillik obuna, Map SDK, savdo markazlari segmenti; "bepul xaritalashni boshlash" mumkin | Aniq narx yo'q, "sales bilan bog'laning". **Fikr:** portfolio va 1–2 hafta uchun ortiqcha; buyurtmachi katta bo'lsa 2-bosqichda variant |
| 7 | Pathpal / indoor-wayfinder (ochiq kod) | [GitHub](https://github.com/KnotzerIO/indoor-wayfinder) | React + Vite + TypeScript; xarita SVG; yo'llar SVG da chizilgan, Dijkstra algoritmi bilan eng qisqa marshrut; MIT litsenziya, ~120 yulduz | Prototip, backend olib tashlangan, ma'lumot JSON da. **Fikr:** bizning F4 + F15 uchun aynan kerakli yondashuvning ishlaydigan namunasi |

Tekshirilmadi (qo'lda ko'rish kerak): O'zbekistondagi boshqa savdo markazlari (Samarqand Darvoza, Next, Compass)
saytlari va Telegram botlari bormi. Toshkentdagi savdo markazlari ro'yxati: [uzum.uz media](https://uzum.uz/media/uz/toshkentdagi-savdo-markazlari/).

## 2. Qiyin qismlar va ularni hal qilish usullari

### 2.1 Interaktiv qavat xaritasi (F4)

| Usul | Qanday ishlaydi (fakt) | Manba |
|---|---|---|
| **A. O'z SVG xaritamiz** | Har bir do'kon zonasi SVG `<path id=...>`; JS bilan rang beriladi, bosiladi. Pathpal shu yo'l bilan qilingan | [Pathpal](https://github.com/KnotzerIO/indoor-wayfinder), [D3 floor map](https://medium.com/@kamiviolet/using-d3-and-topojson-to-create-a-basic-interactive-floor-map-247eec866c8f) |
| **B. Leaflet + `CRS.Simple`** | Yer sharini emas, tekis rasmni ko'rsatadigan koordinata tizimi: 1 birlik = 1 piksel; zoom va pan tayyor | [Leaflet CRS.Simple](https://leafletjs.com/examples/crs-simple/crs-simple.html), [leaflet-indoor](https://github.com/digitaltom/leaflet-indoor/blob/master/README.md) |
| **C. MapLibre GL + IMDF / indoor= (OSM)** | Haqiqiy geografik indoor xarita, qavatlar (level) bilan; ochiq kodli plaginlar bor | [maplibre-gl-indoorequal](https://github.com/indoorequal/maplibre-gl-indoorequal), [MapLibre + IMDF](https://speakerdeck.com/kyotonagoya/implementing-interactive-indoor-maps-with-maplibre-and-imdf) |
| **D. Tayyor SaaS (Mappedin)** | Xaritani ular chizadi, SDK bilan ulaysiz; narx maydonga qarab | [Mappedin pricing](https://mappedin.com/pricing) |

TZ ning o'zi "SVG zonalar (`store_id` bilan)" deydi (PRD F4). **Fikr:** A usuli TZ ga to'g'ridan-to'g'ri mos, kutubxonasiz
ishlaydi va o'rganish uchun eng foydali. Zoom/pan uchun kichik kutubxona (masalan `svg-pan-zoom` yoki
`react-zoom-pan-pinch`) qo'shiladi; bu Faza 3 da tanlanadi. B — agar qavat rejasi rasm (PNG/PDF) bo'lib kelsa yaxshi.
C va D — haqiqiy, katta bino uchun, MVP ga ortiqcha.

### 2.2 Marshrut (F15, Should)

- **Fakt:** Pathpal yo'laklarni SVG chiziqlari sifatida chizadi va Dijkstra bilan eng qisqa yo'lni topadi ([GitHub](https://github.com/KnotzerIO/indoor-wayfinder)).
- **Fakt:** Westfield foydalanuvchiga boshlang'ich nuqtani tanlatadi va lift/pandus marshrutini alohida beradi ([Westfield](https://www.westfield.com.au/geelong/news/4XbDNVb7yToayadJaKVGIP/in-app-map)).
- **Fakt:** Aniq joylashuv (Dubai Mall) beacon uskunalarini talab qiladi ([Mappedin](https://www.mappedin.com/blog/company/customer-examples/navigating-5m-sqft-of-premium-retail-space-at-the-dubai-mall/)); TZ bu o'rniga 2-bosqichda QR kodlarni taklif qiladi.
- **Fikr:** Yo'laklarni **graf** sifatida saqlaymiz: tugunlar (kirish, burilish, do'kon eshigi, lift) va qirralar (masofa).
  Bir qavat uchun 30–60 tugun yetadi; Dijkstra/A* brauzerda millisekundlarda ishlaydi. Qavatlar orasi lift/eskalator
  tugunlari orqali ulanadi. Grafni admin panelda chizish qiyin, shuning uchun pilotda uni JSON fayl sifatida qo'lda yozish mumkin.

### 2.3 Lotin/kirill qidiruv (F3)

- **Fakt:** PostgreSQL `pg_trgm` ikki satr o'xshashligini trigrammalar bo'yicha o'lchaydi (`similarity`, `%`, `word_similarity`), GIN/GiST indekslari `LIKE/ILIKE` ni ham tezlashtiradi ([PostgreSQL docs](https://postgresql.org/docs/current/pgtrgm.html)). Django ORM da bu `trigram_similar` sifatida bor ([Django docs](https://docs.djangoproject.com/en/5.2/ref/contrib/postgres/lookups)).
- **Fakt:** O'zbek transliteratsiya kutubxonalari bor: JS uchun [lotin-kirill](https://cdn.jsdelivr.net/npm/lotin-kirill@1.2.0/README.md) (npm), Python uchun [UzTransliterator](https://github.com/elmurod1202/UzTransliterator) (MIT, qoida + statistik model).
- **Fikr:** Kirill → lotin deyarli bir ma'noli; lotin → kirill qiyinroq ("sh" = ш yoki с+ҳ?). Shuning uchun har bir do'kon
  uchun bitta `search_text` ustuni saqlaymiz: nom + kalit so'zlar, **lotin** shaklga keltirilgan va kichik harf.
  Foydalanuvchi so'rovi ham lotinga o'giriladi, keyin `pg_trgm` bilan qidiriladi. Bu xato yozishga ham chidamli ("Adidas" / "Адидас" / "adidaz"). TZ 8 da talab qilingan testlar shu funksiyaga yoziladi.

### 2.4 Telegram bot (F7, F8)

- **Fakt (grammY docs):** Long polling — bot Telegramdan o'zi so'raydi, ochiq URL va SSL kerak emas, doim yoqilgan serverga mos.
  Webhook — Telegram yangilanishni sizning HTTPS URL ingizga yuboradi; serverless (Vercel, Cloudflare) ga mos, lekin
  handler tez tugashi kerak (grammY da 10 s), aks holda Telegram qayta yuboradi ([grammY](https://grammy.dev/guide/deployment-types)). Python uchun aiogram 3 ham ikkala rejimni qo'llaydi ([aiogram webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html)).
- **Fakt:** Bot inline tugma (`web_app`) yoki menyu tugmasi orqali Mini App ochadi ([Telegram](https://core.telegram.org/bots/webapps)). Mini App dan kelgan `initData` serverda HMAC-SHA256 bilan tekshirilishi kerak (kalit: "WebAppData" + bot token), `auth_date` muddati ham ([docs.telegram-mini-apps.com](https://docs.telegram-mini-apps.com/platform/init-data)).
- **Fikr:** MVP da "Xaritada ko'rish" oddiy URL tugmasi (sayt mobil sahifasi) bo'ladi, Mini App 2-bosqichda (PRD F16).
  Ijarachi rejimi uchun bot foydalanuvchining Telegram ID si admin panelda do'konga bog'lanadi; tekshiruv shu ID bo'yicha.

### 2.5 Shaxsiy ma'lumot va server joylashuvi (huquqiy)

- **Fakt:** O'zbekiston "Shaxsga doir ma'lumotlar to'g'risida"gi qonuni (ZRU-547, 2021-yil 16-apreldan) O'zbekiston fuqarolarining
  shaxsiy ma'lumotlari O'zbekiston hududidagi texnik vositalarda yig'ilishi va saqlanishini talab qiladi; buzilishi sayt bloklanishiga olib kelishi mumkin ([DLA Piper](https://www.dlapiperdataprotection.com/index.html?t=law&c=UZ), sahifa 2025-01-27 da yangilangan).
- **Fakt:** 2026-yil mart oyida qonunga o'zgartirish haqida xabar bor ([daryo.uz](https://daryo.uz/en/2026/03/29/uzbekistan-amends-personal-data-law-for-domestic-storage-and-regulated-foreign-processing/)); maqolani ochib bo'lmadi, mazmuni tekshirilmadi.
- **Fikr:** Portfolio demo (o'ylab topilgan ma'lumot) uchun xorijiy bepul hosting yetarli. Haqiqiy buyurtmachi uchun ijarachilarning
  telefon va Telegram ID si shaxsiy ma'lumot, demak production baza O'zbekistondagi serverda bo'lishi kerak bo'lishi mumkin.
  Bu buyurtmachi va yurist hal qiladigan savol (OPEN_QUESTIONS #21).

## 3. Stack va vositalar

TZ taklifi: Next.js/React, REST/GraphQL API, PostgreSQL, ob'ektli media saqlash, Telegram Bot API webhook.

### 3.1 Ilova stack variantlari

| Variant | Afzalligi | Kamchiligi | Narx | Manba |
|---|---|---|---|---|
| **A. Next.js (bitta TypeScript loyiha) + Payload CMS 3 (admin) + PostgreSQL + grammY (bot)** | TZ taklifiga to'liq mos; SSR va SEO tayyor; Payload Next.js ichiga o'rnatiladi va admin panel, rollar (access control), lokalizatsiya (uz/ru) beradi; bitta til (TS) hamma joyda | O'rganish hajmi katta (React, Next.js App Router, Payload konfiguratsiyasi); Payload ning o'z qoidalari bor | Payload ochiq kodli, obunasiz | [Payload 3.0](https://payloadcms.com/posts/blog/payload-30-the-first-cms-that-installs-directly-into-any-nextjs-app), [Payload RBAC](https://payloadcms.com/posts/guides/setting-up-auth-and-role-based-access-control-in-nextjs-payload), [grammY](https://grammy.dev/guide/deployment-types) |
| **B. Django (backend + tayyor admin) + Next.js yoki Django shablonlari (sayt) + aiogram 3 (bot)** | Django admin tayyor (CRUD, foydalanuvchilar, guruhlar/ruxsatlar); `pg_trgm` qidiruv ORM da bor; Python o'rganish oson | Ikki til va ikki loyiha (agar frontend Next.js bo'lsa); deploy murakkabroq; Django admin dizayni "premium" emas, faqat ichki foydalanish uchun | Bepul, ochiq kod | [Django Postgres lookups](https://docs.djangoproject.com/en/5.2/ref/contrib/postgres/lookups), [aiogram](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html) |

Har ikkisida: ma'lumotlar bazasi **PostgreSQL** (TZ taklifi; `pg_trgm` qidiruv uchun kerak).

### 3.2 Hosting va xizmatlar (bepul limitlar)

| Xizmat | Nima uchun | Bepul limit (fakt) | Muhim cheklov | Manba (tekshirildi 2026-12-13) |
|---|---|---|---|---|
| Vercel Hobby | Next.js sayt | 100 GB transfer, 1 mln function chaqiruv, 4 CPU-soat, 5 000 rasm transformatsiyasi / oy; funksiya 300 s gacha | Shartlar: Hobby faqat **shaxsiy yoki notijorat** foydalanish uchun. Portfolio demo — mos; haqiqiy buyurtmachi — Pro ($20/oy) | [Hobby plan](https://vercel.com/docs/plans/hobby), [Terms (ConductAtlas)](https://conductatlas.com/platform/vercel/vercel-terms-of-service/provision/CA-P-048642/hobby-plan-personal-non-commercial-use-only/) |
| Neon Free | PostgreSQL | 1 GB / loyiha, 100 CU-soat / oy, 5 GB egress; 5 daqiqa harakatsizlikda uxlaydi | Egress oshsa compute to'xtaydi (HTTP 402) | [Neon free plan](https://neon.com/docs/introduction/free-plan) |
| Supabase Free | PostgreSQL + fayl saqlash | 2 loyiha, 500 MB baza, 1 GB fayl, 5 GB egress | Harakatsiz loyiha pauza qilinadi | [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase) |
| Render Free | Django yoki bot serveri | 750 instance-soat / oy; 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onish ~1 daqiqa | Bepul Postgres 1 GB, **30 kundan keyin o'chadi** | [Render free](https://render.com/docs/free) |
| Railway | Doim yoqilgan bot / backend | Free: $5 / oy foydalanish, 0.5 GB RAM; Hobby: $5 / oy (ichida $5 resurs) | Free ilovalar uxlashi mumkin | [Railway plans](https://docs.railway.com/pricing/plans) |
| Cloudflare R2 | Rasm va video (do'kon fotolari, banner) | 10 GB saqlash, 1 mln yozish, 10 mln o'qish / oy; trafik (egress) bepul | — | [R2 pricing](https://developers.cloudflare.com/r2/pricing) |

## 4. AI modellar / API lar

MVP da AI funksiya talab qilinmagan (PRD v0.2 da yo'q), shuning uchun bu bo'lim bo'sh. Kelajak g'oyasi (taklif,
buyurtmachi talabi emas): ijarachi yuborgan matnni avtomatik uz/ru tarjima qilish yoki qidiruvda sinonimlarni tushunish.

| Model / API | Nima uchun | Narx | Cheklov | Manba |
|---|---|---|---|---|
| — | MVP da kerak emas | — | — | — |

## 5. Tavsiya (fikr)

> Bu bo'lim fakt emas, AI xulosasi. Yakuniy stack qarori Faza 3 da dasturchi bilan birga qilinadi
> (dasturchining bilgan texnologiyalari hali so'ralgan, javob kutilmoqda).

1. **Xarita:** o'z SVG xaritamiz (2.1, A usuli) + zoom kutubxonasi. Marshrut — yo'lak grafi + Dijkstra, pilotda graf JSON da.
   SaaS (Mappedin) faqat buyurtmachi katta va haqiqiy bino rejasi bo'lsa.
2. **Qidiruv:** PostgreSQL `pg_trgm` + lotinga keltirilgan `search_text` ustuni + transliteratsiya testlari.
3. **Stack:** dasturchining bilimiga bog'liq. Dastlabki tavsiya **A variant** (Next.js + Payload + PostgreSQL + grammY):
   TZ taklifiga mos, bitta til, admin panel va rollar tayyor, frontend dasturchi uchun backend o'rganish imkoniyati.
   Agar dasturchi Python ni yaxshi bilsa, **B variant** (Django admin) tezroq natija beradi.
4. **Hosting (demo):** Vercel Hobby (sayt + webhook bot) + Neon Free (Postgres) + Cloudflare R2 (media). Hammasi $0.
   Render bepul Postgres 30 kunda o'chishi sababli asosiy baza uchun tanlanmaydi.
5. **Haqiqiy ishga tushirish uchun** (demo emas): Vercel Pro yoki o'z serveri, va O'zbekistondagi baza (2.5, OPEN_QUESTIONS #21).
6. **Bot:** MVP da webhook rejimi (serverless hostingga mos), "Xaritada ko'rish" — sayt sahifasiga URL tugma.

PRD ga ta'siri: yangi talab yo'q. Taklif sifatida: "nogironlar uchun marshrut (lift)" va "journey completed" metrikasi
(Westfield, Dubai Mall) — Could, buyurtmachi tasdiqlasa.

## 6. Qanday tadqiq qilindi (o'rganish uchun)

- **So'rovlar:** "Tashkent City Mall website shops map floor", "Mapsted OR Mappedin pricing 2026", "Leaflet CRS.Simple indoor floor plan",
  "indoor map SVG pathfinding A*", "Vercel Hobby plan limits 2026", "Neon free plan limits 2026", "o'zbek lotin kirill transliteratsiya kutubxona".
- **Kimga ishonildi:** narx va limitlar — faqat xizmatning o'z hujjatlari (vercel.com, neon.com, render.com, ...), chunki blog maqolalari tez eskiradi.
  Funksiyalar — kompaniyaning o'z sahifasi yoki GitHub repo. Huquqiy fakt — xalqaro yuridik firma sharhi (DLA Piper), lekin u 2025-01 da yangilangan,
  shuning uchun yurist bilan tekshirish kerak.
- **Nima qo'lda tekshirilishi kerak:** O'zbekistondagi boshqa mall saytlari va botlari; 2026-yil mart qonun o'zgarishi mazmuni; Payload CMS ning hozirgi versiyasi va litsenziyasi (Faza 3 da).

## Manbalar
- [Tashkent City Mall](https://tcmall.uz) — tekshirildi 2026-12-13
- [Mall of the Emirates — Find a store](https://malloftheemirates.com/en/find-a-store/specialty) — tekshirildi 2026-12-13
- [Mappedin — The Dubai Mall case study](https://www.mappedin.com/blog/company/customer-examples/navigating-5m-sqft-of-premium-retail-space-at-the-dubai-mall/) — tekshirildi 2026-12-13
- [Westfield — in-app navigation](https://www.westfield.com.au/geelong/news/4XbDNVb7yToayadJaKVGIP/in-app-map) — tekshirildi 2026-12-13
- [Yandex Maps — Mega](https://yandex.com.tr/maps/org/mega/1019030627/inside/) — tekshirildi 2026-12-13
- [Mappedin pricing](https://mappedin.com/pricing) — tekshirildi 2026-12-13
- [Pathpal / indoor-wayfinder](https://github.com/KnotzerIO/indoor-wayfinder) — tekshirildi 2026-12-13
- [Leaflet CRS.Simple](https://leafletjs.com/examples/crs-simple/crs-simple.html) — tekshirildi 2026-12-13
- [maplibre-gl-indoorequal](https://github.com/indoorequal/maplibre-gl-indoorequal) — tekshirildi 2026-12-13
- [PostgreSQL pg_trgm](https://postgresql.org/docs/current/pgtrgm.html) — tekshirildi 2026-12-13
- [Django PostgreSQL lookups](https://docs.djangoproject.com/en/5.2/ref/contrib/postgres/lookups) — tekshirildi 2026-12-13
- [UzTransliterator](https://github.com/elmurod1202/UzTransliterator), [lotin-kirill](https://cdn.jsdelivr.net/npm/lotin-kirill@1.2.0/README.md) — tekshirildi 2026-12-13
- [grammY — Long polling vs webhooks](https://grammy.dev/guide/deployment-types) — tekshirildi 2026-12-13
- [aiogram 3 — webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html) — tekshirildi 2026-12-13
- [Telegram Mini Apps](https://core.telegram.org/bots/webapps), [init data validation](https://docs.telegram-mini-apps.com/platform/init-data) — tekshirildi 2026-12-13
- [Payload 3.0](https://payloadcms.com/posts/blog/payload-30-the-first-cms-that-installs-directly-into-any-nextjs-app), [Payload RBAC guide](https://payloadcms.com/posts/guides/setting-up-auth-and-role-based-access-control-in-nextjs-payload) — tekshirildi 2026-12-13
- [Vercel Hobby plan](https://vercel.com/docs/plans/hobby), [Vercel Hobby terms](https://conductatlas.com/platform/vercel/vercel-terms-of-service/provision/CA-P-048642/hobby-plan-personal-non-commercial-use-only/) — tekshirildi 2026-12-13
- [Neon free plan](https://neon.com/docs/introduction/free-plan) — tekshirildi 2026-12-13
- [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase) — tekshirildi 2026-12-13
- [Render free](https://render.com/docs/free) — tekshirildi 2026-12-13
- [Railway plans](https://docs.railway.com/pricing/plans) — tekshirildi 2026-12-13
- [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing) — tekshirildi 2026-12-13
- [DLA Piper — Data protection in Uzbekistan](https://www.dlapiperdataprotection.com/index.html?t=law&c=UZ) — tekshirildi 2026-12-13
- [daryo.uz — 2026 personal data amendment](https://daryo.uz/en/2026/03/29/uzbekistan-amends-personal-data-law-for-domestic-storage-and-regulated-foreign-processing/) — sarlavha ko'rildi, matn ochilmadi
