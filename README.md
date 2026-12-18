<h1 align="center">Legenda Mall</h1>

<p align="center">
  Savdo majmuasi uchun raqamli portal: xaridor kerakli do'konni sayt, xarita yoki Telegram bot orqali tez topadi.<br>
  <sub>Versiya 0.1.0 · web + Telegram bot · Django, Next.js, PostgreSQL</sub>
</p>

> **Hozirgi holat (0.1.0):** backend tayyor: ma'lumotlar bazasi, admin panel, qidiruv va o'qish API si.
> Sayt (Next.js) va jonli havola hali yo'q, ular 0.2.0 da.
> «Legenda Mall» o'ylab topilgan nom, loyihadagi barcha ma'lumot demo.

---

# 1-qism: mahsulot

## Muammo: do'kon qayerda?

Savdo majmuasiga kelgan odam kerakli do'kon qaysi qavatda ekanini bilmaydi va qidirib vaqt yo'qotadi.
Aksiyalar bir joyda e'lon qilinmaydi, do'konlar o'z ma'lumotini o'zi yangilay olmaydi,
ma'muriyat esa xaridorlar nimani qidirayotganini ko'rmaydi.

## Birinchi versiyada rejalashtirilgan imkoniyatlar

- **Do'kon topish:** nom (lotin yoki kirill), kategoriya va qavat bo'yicha.
- **Interaktiv xarita:** tanlangan do'kon qizil belgi va rang bilan ajratiladi.
- **Aksiyalar:** faqat amaldagilari, qaysi do'konga tegishli ekani bilan.
- **Telegram bot:** saytga kirmasdan do'kon, aksiya va aloqani topish.
- **Ijarachi kabineti:** do'kon o'z mahsuloti, narxi va aksiyasini o'zi yangilaydi.
- **Analitika:** ma'muriyat uchun qidiruv va ko'rishlar hisoboti.

Sayt ikki tilda bo'ladi: o'zbek (lotin) va rus. Dizayn eskizlari: [docs/design](docs/design).

---

# 2-qism: dasturchilar uchun

## Arxitektura qisqacha

- **Backend:** Django va Django REST Framework. API, admin panel, ijarachi kabineti va bot shu yerda.
- **Frontend:** Next.js (React, TypeScript). Ommaviy sayt, ma'lumotni API dan oladi.
- **Ma'lumot:** PostgreSQL (Neon), rasmlar Cloudflare R2 da.

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Ishga tushirish (backend)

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
| http://127.0.0.1:8000/health | `{"status": "ok", "version": "0.1.0"}` |
| http://127.0.0.1:8000/api/v1/stores?q=pasoo | Do'kon qidiruvi (lotin, kirill, xato harf bilan) |

API manzillari: `mall`, `categories`, `floors`, `stores` (`?q=&category=&floor=`), `stores/<slug>`, `promotions`;
hammasi `/api/v1/` ostida, faqat o'qish uchun. Batafsil: [ARCHITECTURE.md, 4-bo'lim](docs/ARCHITECTURE.md).

**Testlar:** `python manage.py test` (54 ta). Har push da GitHub Actions ham ishga tushiradi.

## Hujjatlar

[PRD](docs/PRD.md) · [Tadqiqot](docs/RESEARCH.md) · [Arxitektura](docs/ARCHITECTURE.md) · [Bosqichlar](docs/STAGES.md) · [Qarorlar](docs/decisions.md) · [Ochiq savollar](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [O'rganganlarim](ai-log/LEARNING.md)

<sub>Mohirdev end-to-end shabloni asosida qurilmoqda: [guide/README.md](guide/README.md).</sub>
