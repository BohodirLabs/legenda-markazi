# PRD — Product Requirements Document

> Faza 1 da birinchi versiya (nima va nega), Faza 3 da batafsil versiya.
> Stakeholder hal qilishi kerak bo'lgan savollar → `OPEN_QUESTIONS.md`. Taxminlar **ASSUMPTION** deb belgilanadi.

- **Versiya:** 0.4 · **Sana:** 2026-12-17 · **Holat:** reja tasdiqlandi, muddat 27-dekabr (OPEN_QUESTIONS #18, #30)
- **Loyiha:** «Legenda Mall» savdo majmuasi (Toshkent, o'ylab topilgan demo nom) uchun raqamli portal (`projects/mall-portal`)
- **Manbalar:** 3 ta ovozli xabar, buyurtmachining TZ v1.0 (`projects/mall-portal/inputs/04-texnik-topshiriq.md`), `docs/brainstorm/01–05`

> v0.1 dan farqi: buyurtmachining TZ si keldi. Marketplace va onlayn to'lov 3-bosqichga, marshrut
> 2-bosqichga o'tdi (TZ bo'yicha); bot ma'lumot botiga aylandi; analitika, rollar, moderatsiya,
> audit jurnali qo'shildi. Qavatlar, do'konlar, rasmlar **demo ma'lumot** (OPEN_QUESTIONS #4, #9).
>
> v0.3 dan farqi: stack va bot joyi tanlandi (9-bo'lim); ijarachi avval veb-kabinetdan foydalanadi,
> botdagi ijarachi rejimi Should ga o'tdi (F8a, #29); muddat 27-dekabr (#30).

## 1. Muammo
Savdo majmuasiga kelgan yoki kelishni rejalashtirayotgan odam kerakli do'kon qaysi qavatda ekanini
bilmaydi va qidirib vaqt yo'qotadi. Majmuada aksiyalarni e'lon qiladigan, premium darajasini
ko'rsatadigan raqamli vitrina yo'q. Ijarachilar o'z ma'lumotlarini o'zlari yangilay olmaydi,
ma'muriyatda esa qaysi do'kon va aksiyalar qiziqish uyg'otayotgani haqida aniq ma'lumot yo'q.

## 2. Maqsad va muvaffaqiyat mezonlari
TZ dagi maqsad: majmuaning raqamli vitrinasi va navigatsiyasi, xaridorni kerakli do'konga
yo'naltirish, aksiyalardan xabardor qilish, ijarachilarga kontentni boshqarish, ma'muriyat uchun analitika.

KPI (TZ): qidiruv → kartochka ochish; kartochka → aloqa bosish; aksiya ko'rishlar; QR orqali kirish;
kontenti to'liq do'konlar ulushi; xaritadagi xatolar soni. Sayt ko'rishlari real tashrif deb hisoblanmaydi.
Qabul mezoni: asosiy ma'lumot 2–3 bosishda ochiladi.

## 3. Foydalanuvchilar (personas)
| Rol | Kim | Asosiy ehtiyoj |
|---|---|---|
| Rejalashtiruvchi tashrif buyuruvchi | Uyda, telefon yoki kompyuterdan | Do'konlar, aksiyalar, ish vaqti, manzilni oldindan bilish |
| Majmua ichidagi tashrif buyuruvchi | Telefon, mobil internet | Do'konni tez topish va xaritada ko'rish |
| Telegram foydalanuvchisi | Saytga kirmasdan botdan foydalanadi | Do'kon topish, aksiyalar, manzil, aloqa |
| Ijarachi (do'kon) | Majmuadagi do'kon xodimi | O'z do'koni ma'lumoti, mahsulot, narx, aksiyani yangilash |
| Kontent-menejer | Majmua marketingi | Bosh sahifa, do'kon va aksiyalarni boshqarish, ijarachi o'zgarishlarini kuzatish |
| Superadmin | Majmua ma'muriyati | Rollar, qavatlar, butun tizim |
| Analitik | Marketing / direktor | Hisobotlar: kun/hafta/oy |

## 4. Asosiy foydalanish ssenariylari (user stories)
- Men tashrif buyuruvchi sifatida "Oyoq kiyim" kategoriyasini tanlab, do'konlar ro'yxatini ko'rmoqchiman.
- Men tashrif buyuruvchi sifatida do'konni bosganda xaritada uning qavati va joyini rang bilan ajratilgan holda ko'rmoqchiman.
- Men tashrif buyuruvchi sifatida do'kon nomini lotin yoki kirill harfida yozsam ham topilishini xohlayman.
- Men tashrif buyuruvchi sifatida do'konga qo'ng'iroq qilish yoki Telegramiga o'tish imkoniga ega bo'lmoqchiman.
- Men tashrif buyuruvchi sifatida faqat amaldagi aksiyalarni, qaysi do'konga tegishli ekani bilan ko'rmoqchiman.
- Men Telegram foydalanuvchisi sifatida botda do'konni topib, "Xaritada ko'rish" tugmasi orqali uning joyini ochmoqchiman.
- Men ijarachi sifatida veb-kabinet (vaqt yetsa, bot ham) orqali mahsulot, narx va aksiyani qo'shmoqchiman; ular do'konim sahifasida darhol, admin tasdig'isiz chiqadi.
- Men kontent-menejer sifatida ijarachilar nimani o'zgartirganini ko'rishni va noto'g'ri kontentni yashirishni xohlayman.
- Men tashrif buyuruvchi sifatida do'konga yetib borgach "Keldim" tugmasini bosib, do'kon sahifasini ochmoqchiman.
- Men analitik sifatida qaysi qidiruvlar va qaysi do'kon kartochkalari ko'proq ochilayotganini haftalik ko'rmoqchiman.

## 5. Funksional talablar
Muhimlik: Must = MVP (TZ 3-bo'lim); Should = muddat yetsa; Could = keyingi bosqich (TZ 9-bo'lim).

| ID | Talab | Muhimlik | Manba |
|---|---|---|---|
| F1 | Bosh sahifa: ochilganda avval Legenda Mall ko'rinishi, suratlari va ichki atmosferasi (dron video joyi; kontent-menejer boshqaradi), keyin menyu: do'konlar katalogi, kategoriyalar, qidiruv, do'kon sahifasi; ish vaqti, manzil, aloqa, aksiyalar ham shu sahifada | Must | TZ 3; dasturchi, #24 |
| F2 | Do'konlar katalogi: nom, kategoriya, qavat, kalit so'z bo'yicha filtr; natija xaritaga bog'langan | Must | TZ 3 |
| F3 | Qidiruv: o'zbek lotin va kirill, rus tilida | Must | TZ 6 |
| F4 | Interaktiv xarita: qavat tanlash, SVG zonalar (`store_id` bilan), tanlangan do'kon **qizil belgi** va zonani ranglash bilan ajratiladi; "Keldim" tugmasi bosilsa, ajratish o'chadi va do'kon sahifasi ochiladi (#26); masshtab; mobilda to'g'ri ishlaydi | Must | TZ 3, 6 |
| F5 | Do'kon kartochkasi: foto, tavsif, tovar turlari, qavat, ish vaqti, telefon, Telegram, xaritadagi joy | Must | TZ 2, 3 |
| F6 | Aksiyalar: muddat, shart, do'kon, banner; muddat o'tsa avtomatik nofaol. Sayt: `/promotions` ro'yxati va `/promotions/<id>` sahifasi. **ASSUMPTION:** tugagan aksiya sahifasi 404 (OPEN_QUESTIONS #34) | Must | TZ 3 |
| F7 | Telegram bot: til, do'kon/kategoriya qidirish, aksiyalar, manzil/ish vaqti, aloqa, "Xaritada ko'rish" (sayt mobil sahifasi); sayt bilan bitta baza | Must | TZ 3, 4 |
| F8 | Ijarachi veb-kabineti: login bilan kiradi, faqat o'z do'koni; mahsulot, narx, mavjudlik, aksiya qo'shish/tahrirlash. Mahsulotlar shu do'konning o'z sahifasi ichida ko'rinadi (dasturchi, #24) | Must | TZ 4, 5; dasturchi, #29 |
| F8a | Botda ijarachi rejimi: narx va aksiyani yangilash | Should (vaqt yetsa, #29) | TZ 4, 5; dasturchi |
| F9 | Ijarachi o'zgarishlari (mahsulot, narx, aksiya, matn, rasm) **admin tasdig'isiz darhol chiqadi** (dasturchi qarori, #25; TZ 4 va 5 dan farq). Admin noto'g'ri kontentni keyin yashira oladi (**ASSUMPTION**) | Must | Dasturchi, 2026-12-15 |
| F10 | Admin panel: do'konlar, qavatlar, xarita zonalari, kategoriyalar, aksiyalar, rollar (superadmin, kontent-menejer, ijarachi, analitik) | Must | TZ 3, 5 |
| F11 | O'zgarishlar jurnali (audit log): kim, qachon, eski va yangi qiymat. Yozib borish MVP da (**ASSUMPTION**, #25); admin uchun qulay ko'rish ekrani va xabarnoma keyingi bosqichda | Must | TZ 3, 7; dasturchi |
| F12 | Analitika: sayt tashriflari, qidiruvlar, kartochka ko'rishlar, aloqa bosishlar; kun/hafta/oy hisobot | Must | TZ 3 |
| F13 | CSV/Excel orqali do'konlarni import qilish | Should | TZ 8 |
| F14 | Adminlar uchun 2FA | Should; vaqt yetmasa marshrutdan keyin qoldiriladi (dasturchi qarori, #28) | TZ 7 |
| F15 | Xaritada do'kongacha marshrut; boshlang'ich nuqtani foydalanuvchi tanlaydi (kirish yoki boshqa do'kon) (**ASSUMPTION**) | Should; vaqt yetmasa birinchi qoldiriladi (dasturchi qarori, #18, #28) | Brainstorm 03 |
| F15a | QR orqali "Siz shu yerdasiz" boshlang'ich nuqtasi | Could (2-bosqich) | TZ 9 |
| F16 | Telegram Mini App, tovar katalogi, tadbirlar taqvimi, fikr-mulohaza, ijarachi analitikasi | Could (2-bosqich) | TZ 9 |
| F17 | Buyurtma/bron, onlayn to'lov (Click/Payme va boshqalar), yetkazib berish, loyalty, CRM/POS | Could (3-bosqich) | TZ 9 |
| F18 | AI yordamida kartochka qoralamasi: uz/ru tavsif, kalit so'zlar, ijarachi suratidan nom/narx; natijani ijarachining o'zi tekshirib tasdiqlaydi | Could (**taklif**, dasturchi g'oyasi, RESEARCH 4; OPEN_QUESTIONS #22) | Dasturchi, 2026-12-13 |
| F19 | Do'kon sahifasi ichida mahsulot kategoriyalari; sahifaga kirganda avval aksiyadagi mahsulotlar chiqadi | Could (keyingi bosqich, #24) | Dasturchi, 2026-12-15 |

## 6. Nofunksional talablar
- **Responsive:** 360 px dan boshlab telefon, planshet (768 px) va kompyuter (1280 px+) ekranlari, asosiy brauzerlar; mobile-first (buyurtmachi talabi, dasturchi orqali 2026-12-19).
- **Tillar:** o'zbek (lotin) va rus; foydalanuvchi tilni istalgan payt almashtiradi. Kirill faqat qidiruvda. Ingliz tili keyin qo'shiladi, shuning uchun matnlar til qo'shishga tayyor saqlanadi (#27).
- **Dizayn:** zamonaviy, minimalistik, premium, chalg'itmaydigan.
- **Tezlik:** mobil Lighthouse Performance ≥ 80; rasmlarni siqish, lazy loading; mobil internetda yengil sahifalar.
- **SEO:** serverda render, sitemap, meta teglar, strukturalangan ma'lumot.
- **Accessibility:** klaviatura va ekran o'qigich uchun asosiy qulayliklar.
- **Xavfsizlik:** HTTPS, rolga asoslangan kirish, audit jurnali, rate limiting, kiritilgan ma'lumotni tekshirish, Mini App/bot avtorizatsiyasini serverda tekshirish.
- **Shaxsiy ma'lumot:** telefon va Telegram ID faqat zarur bo'lsa; rozilik va maxfiylik siyosati. Xaridordan majburiy ro'yxatdan o'tish talab qilinmaydi.
- **Ishonchlilik:** 99.5% mavjudlik, kunlik backup, xatolar monitoringi (portfolio demo uchun DEPLOY.md da reja sifatida; dasturchi qarori, #19).
- **Egalik:** domen, kod, repo, baza buyurtmachiga tegishli.

## 7. Doiradan tashqari (Out of scope, MVP)
- Marketplace, buyurtma, onlayn to'lov, yetkazib berish (TZ: 3-bosqich).
- QR navigatsiya (TZ: 2-bosqich). Marshrutning o'zi Should sifatida MVP da, muddat yetsa (F15).
- Telegram Mini App (2-bosqich); MVP da xarita sayt mobil sahifasida ochiladi.
- Ingliz tili. Haqiqiy suratga olish (demo uchun stock media).

## 8. Ekranlar / sahifalar ro'yxati
**Sayt:** Bosh sahifa · Do'konlar (filtr, qidiruv) · Do'kon kartochkasi · Xarita (qavatlar) · Aksiyalar · Aksiya sahifasi · Biz haqimizda / manzil / aloqa · Maxfiylik siyosati.
**Admin panel:** Kirish · Do'konlar · Kategoriyalar · Qavatlar va zonalar · Aksiyalar · Foydalanuvchilar va rollar · Audit jurnali · Analitika · Import.
**Telegram bot:** Do'kon topish · Qavatlar xaritasi · Aksiyalar · Biz haqimizda · Manzil/ish vaqti · Bog'lanish · Til · Ijarachi rejimi.

## 9. Texnik yo'nalish (Faza 3 da to'ldiriladi)
TZ taklif qiladi: Next.js/React, REST/GraphQL API, PostgreSQL, ob'ektli media saqlash, Telegram Bot API (webhook).
Bular Research va Planning fazalarida tekshiriladi. Batafsil: `ARCHITECTURE.md`, `decisions.md`.

## 10. Xavf va taxminlar
| Xavf | Ta'siri | Yumshatish |
|---|---|---|
| TZ muddati 8–13 hafta, intensiv muddati 1–2 hafta | Hamma narsa sig'maydi | TZ tavsiyasi: pilot (1 qavat, 10–15 do'kon); Should bandlar kesilishi mumkin |
| Qavat rejalari yo'q | Xarita demo darajasida | O'ylab topilgan qavat rejasi SVG, keyin haqiqiysi bilan almashtiriladi |
| Lotin/kirill qidiruvi | Foydalanuvchi topa olmasligi | Transliteratsiya va testlar (TZ 8) |
| TZ "dastlabki" | Talablar o'zgarishi | O'zgarishlar OPEN_QUESTIONS va decisions.md da |

Asosiy taxminlar (**ASSUMPTION**): demo ma'lumot (1 qavat pilot, 10–15 do'kon); stock media.
Hal qilingan (2026-12-15): demo nom «Legenda Mall» (#20); CSV import quriladi, ishonchlilik talablari reja sifatida (#19); vaqt yetmasa avval marshrut, keyin 2FA qoldiriladi (#28).
