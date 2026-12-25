<h1 align="center">Legenda Mall</h1>

<p align="center">
  Savdo majmuasi uchun raqamli portal: xaridor kerakli do'konni sayt, xarita yoki Telegram bot orqali tez topadi.<br>
  <sub>Versiya 0.5.0 · web + Telegram bot · Django, Next.js, PostgreSQL</sub>
</p>

<p align="center"><a href="https://legenda-mall.vercel.app"><b>Jonli sayt</b></a> · <a href="https://legenda-api.onrender.com/api/v1/stores">API</a> · <a href="#2-qism-dasturchilar-uchun">Dasturchilar uchun</a></p>

> **Hozirgi holat (0.5.0):** sayt jonli: bosh sahifa, do'konlar katalogi, qidiruv, do'kon sahifasi, interaktiv qavat xaritasi va aksiyalar
> (o'zbek va rus tilida, telefon, planshet va kompyuterda). Ijarachi o'z do'konini admin panelda o'zi yangilaydi, o'zgarish saytda bir necha soniyada chiqadi.
> Telegram bot ishlaydi (hozircha sinov boti ulangan). Analitika keyingi versiyada. Yuklangan rasmlar hozircha har deploydan keyin yo'qoladi (R2 kutilmoqda).
> «Legenda Mall» o'ylab topilgan nom, loyihadagi barcha ma'lumot demo.

---

# 1-qism: mahsulot

## Muammo: do'kon qayerda?

Savdo majmuasiga kelgan odam kerakli do'kon qaysi qavatda ekanini bilmaydi va qidirib vaqt yo'qotadi.
Aksiyalar bir joyda e'lon qilinmaydi, do'konlar o'z ma'lumotini o'zi yangilay olmaydi,
ma'muriyat esa xaridorlar nimani qidirayotganini ko'rmaydi.

## Hozir ishlaydi (0.5.0)

- **Do'kon topish:** nom bo'yicha (lotin yoki kirill, bitta harf xato bo'lsa ham), kategoriya, qavat va aksiya filtri.
- **Interaktiv xarita:** do'konni bosing yoki katalog va do'kon sahifasidan "Xaritada ko'rish": zona bo'yaladi, qizil belgi tushadi,
  xarita shu do'konga yaqinlashadi. Telefonda ikki barmoq bilan zoom, kompyuterda tugmalar va klaviatura. "Keldim" do'kon sahifasini ochadi.
- **Do'kon sahifasi:** joylashuv, ish vaqti, aksiyalar, mahsulot va narxlar, qo'ng'iroq va Telegram tugmalari.
- **Aksiyalar:** amaldagi aksiyalar ro'yxati va har birining sahifasi, qaysi do'konga tegishli ekani bilan.
- **Telegram bot:** saytga kirmasdan do'konni nomi yoki kategoriyasi bo'yicha topish, kartochka (qavat, ish vaqti, telefon, aksiyalar),
  "Xaritada ko'rish" tugmasi, manzil va aloqa. Ma'lumot sayt bilan bitta bazadan.
- **Ijarachi kabineti:** do'kon egasi admin panelda faqat o'z do'koni, mahsulot, narx, rasm va aksiyalarini o'zgartiradi;
  saqlagach sayt bir necha soniyada yangilanadi. Har o'zgarish jurnalga yoziladi (kim, qachon, eski va yangi qiymat).
- **Kontent-menejer:** do'kon, mahsulot va aksiyani yashiradi yoki qaytaradi. Login 5 ta noto'g'ri paroldan keyin 15 daqiqaga bloklanadi.
- **Bosh sahifa:** ish vaqti, kategoriyalar, amaldagi aksiyalar, manzil va aloqa.
- **Ikki til:** o'zbek (lotin) va rus.
- **Har qanday ekran:** telefon, planshet va kompyuter.

<p align="center">
  <img src="docs/readme/phone-home.png" alt="Telefonda bosh sahifa: ish vaqti, qidiruv, kategoriyalar" width="24%">
  <img src="docs/readme/phone-store.png" alt="Telefonda Passo do'koni sahifasi: joylashuv, qo'ng'iroq, narxlar" width="24%">
  <img src="docs/readme/phone-map.png" alt="Telefonda xarita: Passo zonasiga yaqinlashtirilgan, qizil belgi va Keldim tugmasi" width="24%">
</p>
<img src="docs/readme/desktop-map.png" alt="Kompyuterda qavat xaritasi: 12 do'kon, Passo tanlangan va qizil belgi bilan, yon panelda Keldim" width="100%">
<img src="docs/readme/desktop-catalog.png" alt="Kompyuterda do'konlar katalogi: qidiruv, kategoriya filtri, 4 ustunli ro'yxat" width="100%">

<sub>Skrinshotlar jonli saytdan, demo ma'lumot bilan (2026-12-20).</sub>

## Birinchi versiyada rejalashtirilgan imkoniyatlar

- **Do'kon topish:** nom (lotin yoki kirill), kategoriya va qavat bo'yicha.
- **Interaktiv xarita:** tanlangan do'kon qizil belgi va rang bilan ajratiladi.
- **Aksiyalar:** faqat amaldagilari, qaysi do'konga tegishli ekani bilan.
- **Ijarachi kabineti:** do'kon o'z mahsuloti, narxi va aksiyasini o'zi yangilaydi.
- **Analitika:** ma'muriyat uchun qidiruv va ko'rishlar hisoboti.

Sayt ikki tilda bo'ladi: o'zbek (lotin) va rus. Dizayn eskizlari: [docs/design](docs/design).

---

# 2-qism: dasturchilar uchun

## Arxitektura qisqacha

- **Backend:** Django va Django REST Framework. API, admin panel, ijarachi kabineti va bot shu yerda.
- **Frontend:** Next.js (React, TypeScript). Ommaviy sayt, ma'lumotni API dan oladi.
- **Ma'lumot:** PostgreSQL (Neon). Rasmlar Stage 4 dan Cloudflare R2 da.

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Ishga tushirish: backend

Kerak: Python 3.14, PostgreSQL 18 bazasi ([Neon](https://neon.tech) bepul rejasi yetadi; `pg_trgm` kengaytmasi migratsiya bilan yoqiladi).

```bash
git clone https://github.com/BohodirLabs/legenda-markazi.git
cd legenda-markazi
cp .env.example .env          # DATABASE_URL, DJANGO_SECRET_KEY, DJANGO_DEBUG=True ni to'ldiring

cd backend
python -m venv .venv
.venv/Scripts/activate        # Windows; macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

python manage.py migrate
python manage.py seed_demo        # demo: 1 qavat, 12 do'kon, 3 aksiya (qayta ishga tushirsa bo'ladi)
python manage.py createsuperuser  # admin panel uchun
python manage.py runserver
```

Keyin oching:

| Manzil | Nima |
|---|---|
| http://127.0.0.1:8000/admin/ | Admin panel |
| http://127.0.0.1:8000/health | `{"status": "ok", "version": "0.5.0"}` |
| http://127.0.0.1:8000/telegram/webhook | Bot webhook'i: `TELEGRAM_WEBHOOK_SECRET` bo'lmasa 404 ([DEPLOY.md, 4b](docs/DEPLOY.md)) |
| http://127.0.0.1:8000/api/v1/stores?q=pasoo | Do'kon qidiruvi (lotin, kirill, xato harf bilan) |

API manzillari: `mall`, `categories`, `floors`, `stores` (`?q=&category=&floor=`), `stores/<slug>`, `promotions`;
hammasi `/api/v1/` ostida, faqat o'qish uchun. Batafsil: [ARCHITECTURE.md, 4-bo'lim](docs/ARCHITECTURE.md).

**Testlar:** `python manage.py test --noinput` (157 ta; Neon da bir necha daqiqa oladi). Har push da GitHub Actions ham ishga tushiradi.

## Ishga tushirish: sayt

Kerak: Node.js 24 (CI dagidek) va ishlab turgan backend (yuqoridagi `runserver`): sahifalar build paytida API dan olinadi.

```bash
cd frontend
cp .env.example .env.local    # API_URL va NEXT_PUBLIC_API_URL: http://127.0.0.1:8000
npm install
npm run dev                   # http://localhost:3000/uz yoki /ru, xarita: /uz/map
```

**Testlar:** `npm test` (57 ta: transliteratsiya, katalog filtri, xarita mantiqi), `npm run lint`.

## Deploy

Sayt Vercel da, API Render da, baza Neon da (hammasi bepul tarifda). Qayta deploy qilish, tekshiruvlar
va orqaga qaytarish (rollback): [docs/DEPLOY.md](docs/DEPLOY.md).

## Hujjatlar

[PRD](docs/PRD.md) · [Tadqiqot](docs/RESEARCH.md) · [Arxitektura](docs/ARCHITECTURE.md) · [Bosqichlar](docs/STAGES.md) · [Qarorlar](docs/decisions.md) · [Ochiq savollar](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [O'rganganlarim](ai-log/LEARNING.md)

<sub>Mohirdev end-to-end shabloni asosida qurilmoqda: [guide/README.md](guide/README.md).</sub>
