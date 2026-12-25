# Research

> Faza 2. Har bir fakt manba havolasi va tekshirilgan sana bilan. Faktlar va fikrlar alohida.
> Asos: `docs/PRD.md` v0.2 (TZ MVP + marshrut "Should"), TZ v1.0 (`projects/mall-portal/inputs/04-texnik-topshiriq.md`).

- **Sana:** 2026-12-13; hosting bo'limlari (3.2–3.5, 5) 2026-12-15 da faqat bepul variantga yangilandi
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
| **B. Django + DRF (API, admin, rollar) + Next.js/React (ommaviy sayt) + aiogram 3 (bot)** | Django admin tayyor (CRUD, foydalanuvchilar, guruhlar/ruxsatlar); `pg_trgm` qidiruv ORM da bor; bot Django bilan bitta loyihada, bitta bazada; frontend alohida — React, SVG xarita va SSR ni o'rganish imkoniyati | Ikki til (Python + TypeScript) va ikki deploy (API serveri + frontend); CORS va API dizaynini o'rganish kerak; Django admin dizayni "premium" emas, lekin u faqat ichki foydalanish uchun | Bepul, ochiq kod | [Django Postgres lookups](https://docs.djangoproject.com/en/5.2/ref/contrib/postgres/lookups), [aiogram](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html), [grammY/umumiy rejimlar](https://grammy.dev/guide/deployment-types) |

Dasturchi profili (2026-12-13 javobi): Python/Django ni biladi, **frontend ni o'rganmoqchi**; hosting **faqat bepul ($0)** (2026-12-15 da yangilandi, oldin $5 gacha edi).

Har ikkisida: ma'lumotlar bazasi **PostgreSQL** (TZ taklifi; `pg_trgm` qidiruv uchun kerak).

### 3.2 Hosting va xizmatlar (bepul limitlar)

| Xizmat | Nima uchun | Bepul limit (fakt) | Muhim cheklov | Manba (tekshirilgan sana) |
|---|---|---|---|---|
| Vercel Hobby | Next.js sayt | 100 GB transfer, 1 mln function chaqiruv, 4 CPU-soat, 5 000 rasm transformatsiyasi / oy; funksiya 300 s gacha | Shartlar: faqat **shaxsiy yoki notijorat** foydalanish | [Hobby plan](https://vercel.com/docs/plans/hobby), [Vercel Terms](https://vercel.com/legal/terms) (2026-12-15) |
| Neon Free | PostgreSQL | 1 GB / loyiha, 100 CU-soat / oy, 5 GB egress / oy; 5 daqiqa harakatsizlikda uxlaydi (o'chirib bo'lmaydi); `pg_trgm` bor | Egress oshsa compute to'xtaydi (HTTP 402); 1 GB to'lsa yozuv xato beradi | [Neon plans](https://neon.com/docs/introduction/plans), [pg_trgm](https://neon.com/docs/extensions/pg_trgm) (2026-12-15) |
| Supabase Free | PostgreSQL + fayl saqlash | 2 loyiha, 500 MB baza, 1 GB fayl, 5 GB egress | Harakatsiz loyiha pauza qilinadi | [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase) (2026-12-13) |
| Render Free | Django yoki bot serveri | 750 instance-soat / oy; 0.1 CPU, 512 MB RAM; Hobby workspace da 5 GB trafik / oy; 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onish ~1 daqiqa | Faqat web service bepul (background worker emas); bepul Postgres 1 GB, **30 kundan keyin tugaydi** | [Render free](https://render.com/docs/free), [Render pricing](https://render.com/pricing) (2026-12-15) |
| Railway | Backend yoki bot | Hobby: $5 / oy, doim yoqilgan. Free: $0, oyiga $5 resurs, 0.5 GB RAM | **Tavsiya qilinmaydi: doim yoqilgan tarifi pullik.** Free da servis 5–10 daqiqada uxlaydi; $5 resurs tugasa to'xtaydi | [Railway plans](https://docs.railway.com/pricing/plans), [Free trial](https://docs.railway.com/reference/pricing/free-trial) (2026-12-15) |
| Cloudflare R2 | Rasm va video (do'kon fotolari, banner) | 10 GB saqlash, 1 mln yozish (Class A), 10 mln o'qish (Class B) / oy; trafik (egress) bepul | Faqat Standard saqlash turi; `r2.dev` manzili production uchun emas; limitdan oshgani pullik | [R2 pricing](https://developers.cloudflare.com/r2/pricing/), [Public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/) (2026-12-15) |

### 3.3 Django uchun bepul muqobillar (tekshirildi 2026-12-15)

Jadvaldagi hamma narsa **Fakt**; "yozilmagan" = o'qilgan rasmiy sahifada topilmadi.

| Xizmat | Doimiy bepulmi | Resurs va limit | Uxlaydimi | Karta | Muhim cheklov | Manba |
|---|---|---|---|---|---|---|
| Render Free | Ha | 0.1 CPU, 512 MB RAM; 750 soat / oy | Ha: 15 daqiqa kiruvchi trafik bo'lmasa; uyg'onish ~1 daqiqa | Shart deb yozilmagan | Shell/SSH va doimiy disk yo'q; istalgan payt qayta ishga tushishi mumkin | [Render free](https://render.com/docs/free) |
| Vercel Functions (Python) | Ha (Hobby) | 3.2 dagi Hobby limitlari; Python bundle 500 MB gacha | Doimiy server emas, funksiya so'rov kelganda ishlaydi | Yozilmagan | Django rasman qo'llanadi (WSGI/ASGI); faqat notijorat | [Python runtime](https://vercel.com/docs/functions/runtimes/python), [Django](https://vercel.com/docs/frameworks/full-stack/django) |
| Koyeb Free | Ha ("forever free tier") | 0.1 vCPU, 512 MB RAM, 2 GB SSD; 1 ta instance | Ha: 1 soat trafik bo'lmasa, o'chirib bo'lmaydi; bepul instance uchun uyg'onish vaqti yozilmagan | FAQ: karta so'raladi, $29 vaqtincha band qilinadi (faqat bepul hisobga ham tegishlimi, yozilmagan) | Worker servis bo'lolmaydi; "production uchun emas" | [Instances](https://www.koyeb.com/docs/reference/instances), [FAQ](https://www.koyeb.com/docs/faqs/pricing) |
| Google Cloud Run | Ha (Free Tier, tugash sanasi yo'q) | 2 mln so'rov, 360 000 GB-soniya, 180 000 vCPU-soniya / oy | Ha, nolga tushadi; bo'sh instance 15 daqiqagacha saqlanishi mumkin | Billing hisobi shart | Limitdan oshsa pullik; $300 kredit esa 90 kunlik **sinov** | [Free tier](https://docs.cloud.google.com/free/docs/free-cloud-features), [Autoscaling](https://docs.cloud.google.com/run/docs/about-instance-autoscaling) |
| PythonAnywhere Free | Aniq emas: "$0/month", lekin web app "1 month expiry" | 1 web app, 1 worker, 512 MB disk, 100 CPU-soniya | Yozilmagan | Yozilmagan | Chiqish faqat ruxsat etilgan saytlarga, HTTP(S) orqali | [Pricing](https://www.pythonanywhere.com/pricing/), [Free features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) |

**Fikr:** PythonAnywhere bizga mos emas: chiqish faqat HTTP(S), Neon ga oddiy PostgreSQL ulanishi esa HTTP emas.
Vercel da Django ishlatilsa server uxlash muammosi yumshaydi va xizmatlar soni bittaga kamayadi, lekin sayt va API
bitta Hobby limitini bo'lishadi; sovuq start vaqti o'lchanmagan. Yakuniy tanlov Faza 3 da.

### 3.4 Bepul variantning kamchiliklari (tekshirildi 2026-12-15)

**Uxlash**
- **Fakt:** Render Free 15 daqiqa kiruvchi trafik bo'lmasa uxlaydi, uyg'onishi taxminan 1 daqiqa ([Render](https://render.com/docs/free)).
- **Fikr:** Shuning uchun uxlagan paytda bot birinchi xabarga ~1 daqiqa kech javob beradi. Sayt ham API dan ma'lumot kutsa, birinchi ochilish shuncha sekin bo'ladi; sahifalarni keshlash buni yumshatishi mumkin.
- **Fakt:** Neon Free 5 daqiqa harakatsizlikda uxlaydi, buni o'chirib bo'lmaydi ([Neon plans](https://neon.com/docs/introduction/plans)); uyg'onishi odatda bir necha yuz millisekund ([Neon latency](https://neon.com/docs/connect/connection-latency)).
- **Fikr:** Neon uyqusi deyarli sezilmaydi, asosiy kechikish Django serveridan keladi.

**Limit tugasa**
- **Fakt:** Render da 750 soat tugasa, hamma bepul web servislar keyingi oygacha to'xtatiladi. Tashqi baza yoki API ga g'ayrioddiy ko'p trafik yuborsa ham to'xtatilishi mumkin ([Render](https://render.com/docs/free)).
- **Fakt:** Neon da 1 GB to'lsa, hajmni oshiradigan yozuvlar xato beradi, ma'lumot o'chmaydi; CU-soat yoki egress tugasa baza to'xtaydi ([Neon plans](https://neon.com/docs/introduction/plans)).
- **Fakt:** Vercel Hobby limiti oshsa, o'sha funksiyadan 30 kun o'tguncha foydalanib bo'lmaydi ([Hobby](https://vercel.com/docs/plans/hobby)).
- **Fikr:** 10–15 ta demo do'kon uchun 1 GB yetadi, chunki rasmlar R2 da turadi. Uzoq muddatda audit jurnali va analitika bazani to'ldirishi mumkin.

**Foydalanish shartlari**
- **Fakt:** Vercel Hobby faqat shaxsiy yoki notijorat foydalanish uchun ([Vercel Terms](https://vercel.com/legal/terms)).
- **Fikr:** Portfolio demo bunga mos. Haqiqiy savdo markazi tijoriy, unga bu variantni topshirib bo'lmaydi.
- **Fakt:** R2 ning `r2.dev` manzili tezligi cheklangan va faqat ishlab chiqish uchun; production uchun o'z domeni kerak ([R2 public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/)).
- **Fakt:** R2 ni yoqish uchun checkout orqali obuna qo'shiladi, limitdan oshgani pullik ([R2 get started](https://developers.cloudflare.com/r2/get-started/)). Karta shartmi, sahifada yozilmagan: **qo'lda tekshirish kerak**.

**Umumiy**
- **Fikr:** 99.5% mavjudlikni uxlaydigan bepul serverda va'da qilib bo'lmaydi; shuning uchun u demo da faqat reja (OPEN_QUESTIONS #19).

### 3.5 Bot uchun bepul yo'llar (faqat ma'lumot, qaror yo'q; tekshirildi 2026-12-15)

Umumiy **faktlar**: webhook va `getUpdates` (long polling) bir vaqtda ishlamaydi; webhook 2XX javob olmasa, Telegram so'rovni
"oqilona son"da takrorlaydi; yangilanishlar 24 soatdan ortiq saqlanmaydi ([Bot API](https://core.telegram.org/bots/api)).
Telegram ning aniq timeout qiymati o'qilgan rasmiy sahifalarda yozilmagan.

| Yo'l | Qanday ishlaydi | Uxlaydimi | Fakt (cheklov) | Fikr |
|---|---|---|---|---|
| 1. Webhook, Render Free da Django bilan birga | Telegram xabarni Django manziliga yuboradi | Ha | Uyg'onish ~1 daqiqa ([Render](https://render.com/docs/free)) | Eng oddiy: bitta loyiha, bitta deploy. Xabar yo'qolmasligi kerak (Telegram takrorlaydi), lekin birinchi javob kech; takror kelgan xabarni ikki marta bajarmaslik kerak |
| 2. Webhook, Vercel Functions (Python) | Xabar kelganda funksiya ishga tushadi | Doimiy server yo'q, ~1 daqiqalik uyg'onish ham yozilmagan | Python ASGI/WSGI qo'llanadi ([Python runtime](https://vercel.com/docs/functions/runtimes/python)); funksiya 300 s gacha ([Hobby](https://vercel.com/docs/plans/hobby)) | Uxlash muammosini yechishi mumkin. Bot Render dagi API ni chaqirsa, baribir kutadi; bazaga to'g'ridan-to'g'ri ulanishi kerak |
| 3. Webhook, Cloudflare Workers | Xuddi shunday, Cloudflare tarmog'ida | Doimiy server yo'q | 100 000 so'rov / kun, so'rovga 10 ms CPU ([limits](https://developers.cloudflare.com/workers/platform/limits/)); Python paketlari cheklangan, aiogram haqida yozilmagan ([packages](https://developers.cloudflare.com/workers/languages/python/packages/)) | 10 ms CPU Python bot uchun kam bo'lishi mumkin; botni TypeScript da (grammY) yozish kerak bo'lishi ehtimoli bor |
| 4. Long polling, doim yoqilgan bepul server | Bot o'zi so'rab turadi | — | Tekshirilganlar ichida topilmadi: Render da bepul worker yo'q, Koyeb Free worker bo'lolmaydi, Railway Free uxlaydi, PythonAnywhere Free da always-on task yo'q | Long polling chiquvchi trafik, shuning uchun Render ni uyg'oq ushlamaydi. Lokal ishlab chiqish uchun yaxshi |
| 5. 1-yo'l + tashqi ping | Boshqa xizmat har ~10 daqiqada serverga so'rov yuboradi | Amalda yo'q | Render hujjatida ping haqida qoida topilmadi; AUP cheklovlarni "chetlab o'tish"ni taqiqlaydi ([AUP](https://render.com/acceptable-use)) | Bitta servis uchun 750 soat bir oyga (744 soat) yetadi. Lekin AUP ga zid deb talqin qilinishi mumkin: Render dan so'rash kerak |

Uxlab qolmaydigan doimiy bepul server topilmadi; eng yaqini serverless webhook (2 va 3). Tanlov: OPEN_QUESTIONS #23.

### 3.6 Bot kutubxonasi sync Django ichida (tekshirildi 2026-12-24)

Savol: bot Django ichida, webhook bilan ishlaydi (#23). Django Render da **gunicorn + WSGI** (sync) da ishlaydi. Qaysi kutubxona shunga mos?

**Faktlar:**
- **aiogram** — oxirgi versiya 3.34.0 (2026-11-22), Python >=3.11, <3.16, 3.14 klassifikatorda bor; "asyncio va aiohttp" ustida yozilgan ([PyPI](https://pypi.org/project/aiogram/)). 3.33.0 uchta xavfsizlik advisory sini tuzatgan, jumladan tarmoq xatolarida bot tokeni oqib chiqishi ([GitHub release](https://github.com/aiogram/aiogram/releases/tag/v3.33.0)). Webhook: tayyor integratsiya faqat aiohttp uchun; boshqa freymvork uchun "o'zingiz integratsiya yozing", `feed_update` / `feed_webhook_update` orqali; `X-Telegram-Bot-Api-Secret-Token` ni doim tekshirish tavsiya qilinadi ([aiogram webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html)).
- **python-telegram-bot (PTB)** — oxirgi versiya 22.8 (2026-06-12), Python >=3.10, 3.14 bor; yagona majburiy bog'liqlik `httpx` ([PyPI](https://pypi.org/project/python-telegram-bot/)). Rasmiy Django misoli (`djangobot.py`) **ASGI + uvicorn** da ishlaydi va `Application` uzoq yashaydigan event loop da ishga tushirilgan bo'lishi kerak (yangilanishlar `update_queue` ga qo'yiladi) ([custom webhook example](https://docs.python-telegram-bot.org/en/stable/examples.customwebhookbot.html); misol kodi sahifadan to'liq o'qilmadi, qisqa mazmuni bo'yicha).
- **Django** — async view WSGI ostida ham ishlaydi, lekin har so'rov uchun bir martalik event loop da va kichik moslashtirish narxi bilan ([Django async](https://docs.djangoproject.com/en/stable/topics/async/)).
- **Telegram Bot API** — `setWebhook(secret_token=...)` bo'lsa, Telegram har so'rovda `X-Telegram-Bot-Api-Secret-Token` sarlavhasini yuboradi (1–256 belgi, `A-Z a-z 0-9 _ -`); faqat HTTPS, portlar 443/80/88/8443 ([Bot API](https://core.telegram.org/bots/api)). Webhook javobining o'zida bitta metod (masalan `sendMessage`) qaytarish mumkin: so'rov kamroq, lekin uning natijasini bilib bo'lmaydi ([Bots FAQ](https://core.telegram.org/bots/faq)).

**Solishtirish:**

| Yo'l | Sync Django (WSGI) ga mosligi | Yangi bog'liqlik | Bizga qulayligi |
|---|---|---|---|
| A. aiogram 3 | Har so'rovda bir martalik loop; aiohttp sessiyasini har safar ochib-yopish kerak; integratsiyani o'zimiz yozamiz | aiogram, aiohttp, pydantic | Router, filtr, holat (FSM) tayyor — ko'p bosqichli dialog uchun yaxshi |
| B. python-telegram-bot | Rasmiy misol ASGI + doim yoqilgan loop talab qiladi → gunicorn ni uvicorn ga almashtirish | PTB, httpx (+ uvicorn) | Hujjati boy; lekin deploy usulini o'zgartiradi |
| C. To'g'ridan Bot API (oddiy HTTPS so'rov) | To'liq mos: oddiy sync Django view, bazaga ORM bilan | Yo'q (standart `urllib`, `revalidate.py` dagi kabi) | Menyu, tugma va `update` dan matnni olishni o'zimiz yozamiz (~100–200 qator) |

**Fikr (tavsiya):** **C — to'g'ridan Bot API.** Bizning bot sodda (til tanlash, menyu, qidiruv, kartochka, aksiyalar): bunga freymvork kerak emas. C hozirgi deploy ni (gunicorn, WSGI) o'zgartirmaydi, yangi bog'liqlik qo'shmaydi (har bog'liqlik — kelajakdagi xavfsizlik yangilanishi, aiogram 3.33.0 dagi kabi), va webhook view ni Django test client bilan oddiy test qilish mumkin. Dasturchi uchun ham foydali: Telegram qanday ishlashini "sehrsiz" ko'radi. A ni tanlash payti: ijarachi bot orqali ko'p bosqichli tahrir qila boshlasa (PRD da "vaqt yetsa"). B faqat butun backend ASGI ga o'tsa ma'noli.

## 4. AI modellar / API lar

Dasturchi qiziqishi (2026-12-13): AI yordamida do'kon ma'lumotlari va rasmlarini to'ldirish. Bu PRD v0.2 da yo'q,
shuning uchun **taklif** (buyurtmachi talabi emas, OPEN_QUESTIONS #22). 2026-12-15 dan admin tasdig'i yo'q (#25),
shuning uchun AI yozgan matnni chiqarishdan oldin ijarachining o'zi tekshirib tasdiqlaydi.

### 4.1 Nima qilish mumkin
| Vazifa | Qanday | Model / vosita |
|---|---|---|
| Kartochka matnini yozish | Do'kon nomi, kategoriya, kalit so'zlardan uz (lotin) va ru tavsif, tovar turlari, teglar (JSON) | Matn LLM (Claude Haiku 5.5 / Sonnet 5.5) |
| Rasmdan ma'lumot olish | Ijarachi vitrina, narx yorlig'i yoki menyu suratini yuboradi → model nom, narx, kategoriyani JSON qilib qaytaradi; ijarachi tekshiradi | Vision LLM (Claude) |
| Qidiruv kalit so'zlari | Har bir do'kon uchun sinonimlar ("krossovka", "кроссовки", "sport poyabzal") → `search_text` ga qo'shiladi (2.3) | Matn LLM |
| Rasmni tozalash | Mahsulot rasmining fonini olib tashlash, bir xil ko'rinish | `rembg` (lokal, CPU) |
| Demo rasmlar yaratish | Portfolio demo uchun o'ylab topilgan do'konlarga banner/vitrina rasmlari | Rasm modeli (Gemini Nano Banana, OpenAI gpt-image) |

### 4.2 Narx va cheklovlar (fakt)
| Model / API | Nima uchun | Narx | Cheklov | Manba (tekshirildi 2026-12-13) |
|---|---|---|---|---|
| Claude Haiku 5.5 | Matn, tarjima, JSON, rasmdan o'qish | $0.10 / 1M input, $0.50 / 1M output (100K tokengacha prompt); Batch API −50% | 100K tokendan uzun prompt 5 baravar qimmat | [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| Claude Sonnet 5.5 | Sifatliroq matn (agar Haiku yetmasa) | $2 / 1M input, $10 / 1M output; Batch −50% | — | [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| Claude vision | Rasm kiritish | Rasm = ⌈eni/28⌉ × ⌈bo'yi/28⌉ token (1000×1000 ≈ 1 296 token) | JPEG/PNG/GIF/WebP, 10 MB gacha | [Claude vision](https://platform.claude.com/docs/en/build-with-claude/vision) |
| Gemini Nano Banana 2.1 | Rasm yaratish | ~$0.034 / rasm (1K); Batch ~$0.017 | Rasm yaratishda bepul tarif yo'q | [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing) |
| OpenAI gpt-image-2.6 | Rasm yaratish | $30 / 1M rasm output token (rasm narxi o'lchamga bog'liq, kalkulyator bilan) | — | [OpenAI pricing](https://developers.openai.com/api/docs/pricing) |
| rembg | Fonni olib tashlash | Bepul (MIT), lokal CPU da ishlaydi | Standart model (RMBG-2.0) **tijoriy foydalanish uchun pullik litsenziya** talab qiladi; boshqa modelni tanlash kerak | [rembg (PyPI)](https://pypi.org/project/rembg/) |

### 4.3 Hisob-kitob (fikr, taxminiy)
- Bitta kartochka (1 rasm ≈ 1 300 token + ko'rsatma ≈ 500 token input, ≈ 400 token javob):
  Haiku 5.5 ≈ **$0.0004**, Sonnet 5.5 ≈ **$0.008**. 15 ta demo do'kon: Haiku ≈ $0.006, Sonnet ≈ $0.11.
- 15 do'kon × 3 demo rasm = 45 rasm × $0.034 ≈ **$1.5** (Nano Banana 2.1).
- Hosting $0, lekin AI API lar **pullik**: to'liq ishlatilsa bir martalik ~$2 gacha. To'liq $0 kerak bo'lsa, AI qismi (F18, Could) qilinmaydi yoki matn qo'lda yoziladi; stock rasm ishlatiladi.

### 4.4 Xavflar (fikr)
- **Halollik:** AI yaratgan rasmni haqiqiy do'kon surati sifatida ko'rsatish xaridorni chalg'itadi. TZ "haqiqiy fotosuratlar"ni so'raydi
  (OPEN_QUESTIONS #9). Shuning uchun AI rasmlar faqat demo uchun, haqiqiy loyihada AI faqat ijarachi yuborgan rasmni tozalaydi.
- **Xato ma'lumot:** model narx yoki ish vaqtini o'ylab topishi mumkin. Har bir AI natija "qoralama" bo'lib, ijarachi tekshirib tasdiqlagandan keyin chiqadi.
- **Kalitlar:** API kalit faqat backend da (`.env`), brauzerga hech qachon chiqmaydi (AGENTS.md 7-bo'lim).
- **Shaxsiy ma'lumot:** AI ga ijarachining telefon raqami yoki Telegram ID si yuborilmaydi.

## 5. Tavsiya (fikr)

> Bu bo'lim fakt emas, AI xulosasi. Dasturchi javobi (Django biladi, frontend o'rganmoqchi, hosting faqat $0) hisobga olindi.
> Yakuniy qaror Faza 3 da (decisions.md).

1. **Stack — B variant:** Django + Django REST Framework (API, admin panel, rollar, audit) + **Next.js (React, TypeScript)** ommaviy sayt uchun
   + aiogram 3 bot Django loyihasi ichida. Nega: backend sizga tanish, shuning uchun asosiy kuch frontend ga (siz o'rganmoqchi bo'lgan qism) ketadi;
   Django admin TZ dagi admin panelning katta qismini bepul beradi; Next.js TZ taklifiga mos va SEO uchun serverda render qiladi.
   A variant (hammasi TypeScript) — backend ni ham noldan o'rganish kerak bo'ladi, 1–2 haftaga og'ir.
2. **Xarita:** React komponentida o'z SVG xaritamiz (2.1, A usuli) + zoom kutubxonasi. Bu frontend o'rganishning eng qiziq qismi.
   Marshrut — yo'lak grafi + Dijkstra, pilotda graf JSON da.
3. **Qidiruv:** PostgreSQL `pg_trgm` (Django `TrigramSimilarity`) + lotinga keltirilgan `search_text` + transliteratsiya testlari.
4. **AI (taklif):** Claude Haiku 5.5 bilan kartochka matni (uz/ru), kalit so'zlar va rasmdan ma'lumot olish; natija qoralama, ijarachi tasdiqlaydi.
   Demo rasmlar uchun Gemini Nano Banana 2.1. Taxminiy xarajat $2 dan kam.
5. **Hosting (faqat bepul, $0; dasturchi qarori 2026-12-15):**

| Qism | Xizmat | Narx | Nega |
|---|---|---|---|
| Next.js sayt | Vercel Hobby | $0 | Next.js uchun eng oson; portfolio = notijorat |
| Django API + admin | Render Free (boshlang'ich nomzod, muqobillar 3.3 da) | $0 | Oddiy Django serveri, cheklovlari rasmiy hujjatda aniq yozilgan; lekin uxlaydi (3.4) |
| Telegram bot | **Ochiq** (OPEN_QUESTIONS #23, variantlar 3.5 da) | $0 | Qaror dasturchida |
| PostgreSQL | Neon Free | $0 | 1 GB, `pg_trgm` bor; Render bepul bazasi 30 kunda tugaydi |
| Rasm va video | Cloudflare R2 | $0 (limit ichida) | 10 GB, egress bepul |

   Pullik muqobil: VPS (oyiga pullik).
6. **Haqiqiy ishga tushirish uchun** (demo emas): tijoriy hosting tarifi va O'zbekistondagi baza (2.5, OPEN_QUESTIONS #21).

PRD ga ta'siri (taklif sifatida, buyurtmachi talabi emas): F18 "AI yordamida kartochka qoralamasi" (Could, OPEN_QUESTIONS #22);
"nogironlar uchun marshrut (lift)" va "journey completed" metrikasi (Westfield, Dubai Mall) — Could.

## 6. Qanday tadqiq qilindi (o'rganish uchun)

- **So'rovlar:** "Tashkent City Mall website shops map floor", "Mapsted OR Mappedin pricing 2026", "Leaflet CRS.Simple indoor floor plan",
  "indoor map SVG pathfinding A*", "Vercel Hobby plan limits 2026", "Neon free plan limits 2026", "o'zbek lotin kirill transliteratsiya kutubxona", "Gemini image generation API pricing", "rembg background removal".
- **Kimga ishonildi:** narx va limitlar — faqat xizmatning o'z hujjatlari (vercel.com, neon.com, render.com, ...), chunki blog maqolalari tez eskiradi.
  Funksiyalar — kompaniyaning o'z sahifasi yoki GitHub repo. Huquqiy fakt — xalqaro yuridik firma sharhi (DLA Piper), lekin u 2025-01 da yangilangan,
  shuning uchun yurist bilan tekshirish kerak.
- **2026-12-24 bot kutubxonasi so'rovlari:** "aiogram 3 latest release PyPI", "python-telegram-bot custom webhook Django", "Django async views under WSGI", "aiogram feed_update custom web framework", "setWebhook secret_token" (faqat core.telegram.org). Versiya va Python qo'llovi — PyPI sahifasining o'zidan, chunki qidiruv natijalari eski nusxani ko'rsatdi (masalan aiogram 3.20 deb).
- **Nima qo'lda tekshirilishi kerak:** R2 ni yoqishda karta so'raladimi; Render serverni ping bilan uyg'oq saqlashga ruxsat beradimi; O'zbekistondagi boshqa mall saytlari va botlari; 2026-yil mart qonun o'zgarishi mazmuni; Payload CMS ning hozirgi versiyasi va litsenziyasi (Faza 3 da).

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
- [Vercel Hobby plan](https://vercel.com/docs/plans/hobby), [Vercel Terms](https://vercel.com/legal/terms), [Vercel Python runtime](https://vercel.com/docs/functions/runtimes/python), [Django on Vercel](https://vercel.com/docs/frameworks/full-stack/django) — tekshirildi 2026-12-15
- [Neon plans](https://neon.com/docs/introduction/plans), [Neon pg_trgm](https://neon.com/docs/extensions/pg_trgm), [Neon latency](https://neon.com/docs/connect/connection-latency) — tekshirildi 2026-12-15
- [Supabase billing](https://supabase.com/docs/guides/platform/billing-on-supabase) — tekshirildi 2026-12-13
- [Render free](https://render.com/docs/free), [Render pricing](https://render.com/pricing), [Render AUP](https://render.com/acceptable-use) — tekshirildi 2026-12-15
- [Railway plans](https://docs.railway.com/pricing/plans), [Railway free trial](https://docs.railway.com/reference/pricing/free-trial) — tekshirildi 2026-12-15
- [Koyeb instances](https://www.koyeb.com/docs/reference/instances), [Koyeb FAQ](https://www.koyeb.com/docs/faqs/pricing) — tekshirildi 2026-12-15
- [Google Cloud Free Tier](https://docs.cloud.google.com/free/docs/free-cloud-features), [Cloud Run autoscaling](https://docs.cloud.google.com/run/docs/about-instance-autoscaling) — tekshirildi 2026-12-15 (Cloud Run narx sahifasi ochilmadi)
- [PythonAnywhere pricing](https://www.pythonanywhere.com/pricing/), [free features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) — tekshirildi 2026-12-15
- [Cloudflare Workers limits](https://developers.cloudflare.com/workers/platform/limits/), [Python packages](https://developers.cloudflare.com/workers/languages/python/packages/) — tekshirildi 2026-12-15
- [Telegram Bot API](https://core.telegram.org/bots/api) — tekshirildi 2026-12-15
- [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing/), [get started](https://developers.cloudflare.com/r2/get-started/), [public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/) — tekshirildi 2026-12-15
- [Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Claude vision](https://platform.claude.com/docs/en/build-with-claude/vision) — tekshirildi 2026-12-13
- [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing) — tekshirildi 2026-12-13 (sahifa nusxasi 2026-10-27)
- [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) — tekshirildi 2026-12-13
- [rembg (PyPI)](https://pypi.org/project/rembg/) — tekshirildi 2026-12-13
- [DLA Piper — Data protection in Uzbekistan](https://www.dlapiperdataprotection.com/index.html?t=law&c=UZ) — tekshirildi 2026-12-13
- [daryo.uz — 2026 personal data amendment](https://daryo.uz/en/2026/03/29/uzbekistan-amends-personal-data-law-for-domestic-storage-and-regulated-foreign-processing/) — sarlavha ko'rildi, matn ochilmadi
- [aiogram — PyPI](https://pypi.org/project/aiogram/) — tekshirildi 2026-12-24
- [aiogram 3.33.0 release](https://github.com/aiogram/aiogram/releases/tag/v3.33.0) — tekshirildi 2026-12-24
- [python-telegram-bot — PyPI](https://pypi.org/project/python-telegram-bot/) — tekshirildi 2026-12-24
- [PTB custom webhook example](https://docs.python-telegram-bot.org/en/stable/examples.customwebhookbot.html) — tekshirildi 2026-12-24
- [Django: Asynchronous support](https://docs.djangoproject.com/en/stable/topics/async/) — tekshirildi 2026-12-24
- [Telegram Bots FAQ](https://core.telegram.org/bots/faq) — tekshirildi 2026-12-24
