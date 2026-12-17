<h1 align="center">Legenda Mall</h1>

<p align="center">
  Savdo majmuasi uchun raqamli portal: xaridor kerakli do'konni sayt, xarita yoki Telegram bot orqali tez topadi.<br>
  <sub>Versiya 0.0.0 · web + Telegram bot · Django, Next.js, PostgreSQL</sub>
</p>

> **Hozirgi holat:** rejalashtirish tugadi, kod hali yozilmagan va jonli havola yo'q.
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

## Ishga tushirish

Hozircha ishga tushiradigan kod yo'q. Yo'riqnoma 0.1.0 versiya bilan qo'shiladi.

## Hujjatlar

[PRD](docs/PRD.md) · [Tadqiqot](docs/RESEARCH.md) · [Arxitektura](docs/ARCHITECTURE.md) · [Bosqichlar](docs/STAGES.md) · [Qarorlar](docs/decisions.md) · [Ochiq savollar](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [O'rganganlarim](ai-log/LEARNING.md)

<sub>Mohirdev end-to-end shabloni asosida qurilmoqda: [guide/README.md](guide/README.md).</sub>
