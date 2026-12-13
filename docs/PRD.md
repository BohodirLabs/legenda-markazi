# PRD — Product Requirements Document

> Faza 1 da birinchi versiya (nima va nega), Faza 3 da batafsil versiya.
> Stakeholder hal qilishi kerak bo'lgan savollar → `OPEN_QUESTIONS.md`. Taxminlar **ASSUMPTION** deb belgilanadi.

- **Versiya:** 0.1 · **Sana:** 2026-12-13 · **Holat:** draft
- **Loyiha:** savdo markazi uchun onlayn portal (`projects/mall-portal`)
- **Manbalar:** buyurtmachining 3 ta ovozli xabari, `docs/brainstorm/01–03`

> Savdo markazining haqiqiy nomi yashirilgan. Demo uchun o'ylab topilgan nom Faza 3 da tanlanadi.
> Qavatlar, do'konlar, mahsulotlar, rasmlar **demo ma'lumot** bo'ladi (OPEN_QUESTIONS #4, #9).

## 1. Muammo
Savdo markaziga kelgan yoki kelishni rejalashtirayotgan odam kerakli do'konni (masalan, bolalar
kiyimi yoki kosmetika) qaysi qavatda ekanini oldindan bilmaydi va markaz ichida qidirib vaqt
yo'qotadi. Markazda zamonaviy sayt yo'q, shuning uchun u o'z darajasini (premium) onlayn
ko'rsata olmaydi, aksiyalarni bir joyda e'lon qilolmaydi. Do'konlar esa onlayn sotish uchun
o'z vositasiga ega emas.

Gapirgan odam savdo markazi xodimi, u bu g'oyalarni **rahbariyatga taklif** qilyapti.
Demak talablar hali rahbariyat tomonidan tasdiqlanmagan (brainstorm/01).

## 2. Maqsad va muvaffaqiyat mezonlari
1. Tashrif buyuruvchi kerakli do'konni va uning joyini **1 daqiqa ichida** topadi.
2. Sayt markazning premium imidjini ko'rsatadi va odamlarni kelishga undaydi.
3. Do'konlar Telegram bot orqali onlayn sota boshlaydi.
4. Markaz aksiya va yangiliklarni o'zi joylab turadi.

Metrikalar (**ASSUMPTION**, buyurtmachi tasdiqlamagan, OPEN_QUESTIONS #11):
- Saytga oylik tashriflar; xaritadan foydalanish ulushi; do'kon sahifasidan "qo'ng'iroq / Telegram" bosishlar.
- Botdagi buyurtmalar soni va to'langan buyurtmalar ulushi; botga ulangan do'konlar soni.

## 3. Foydalanuvchilar (personas)
| Rol | Kim | Asosiy ehtiyoj |
|---|---|---|
| Rejalashtiruvchi tashrif buyuruvchi | Uyda, telefon yoki kompyuterdan kirgan odam | Markazda nima borligini, aksiyalarni ko'rish, kerakli do'konni oldindan topish |
| Markaz ichidagi tashrif buyuruvchi | Markazda turgan, telefondan foydalanayotgan odam | Do'konni tez topish va unga borish yo'lini ko'rish |
| Xaridor (bot) | Telegram orqali mahsulot sotib oluvchi | Do'kon mahsulotini ko'rish, buyurtma berish, onlayn to'lash |
| Do'kon egasi / sotuvchi | Markazdagi do'kon | Mahsulot va narxlarni bot orqali joylash, buyurtmalarni qabul qilish |
| Markaz admini | Savdo markazi xodimi | Do'konlar, kategoriyalar, aksiyalar, xarita ma'lumotlarini boshqarish; do'konlarga bot kirishini berish |

## 4. Asosiy foydalanish ssenariylari (user stories)
- Men tashrif buyuruvchi sifatida "Oyoq kiyim" kategoriyasini tanlab do'konlar ro'yxatini ko'rmoqchiman, chunki menga poyabzal kerak.
- Men tashrif buyuruvchi sifatida do'konni bosganda xaritada uning qavati va joyini qizil nuqta bilan ko'rmoqchiman, chunki uni markazda tez topmoqchiman.
- Men markaz ichidagi tashrif buyuruvchi sifatida turgan joyimdan do'kongacha marshrutni ko'rmoqchiman, chunki adashmasligim kerak.
- Men tashrif buyuruvchi sifatida do'kon nomi yoki mahsulot turini qidirmoqchiman, chunki kategoriyani bilmasligim mumkin.
- Men tashrif buyuruvchi sifatida do'konga qo'ng'iroq qilish yoki uning Telegramiga o'tish imkoniga ega bo'lmoqchiman, chunki mahsulot borligini so'ramoqchiman.
- Men tashrif buyuruvchi sifatida joriy aksiya va chegirmalarni bir joyda ko'rmoqchiman.
- Men xaridor sifatida botda do'kon mahsulotlarini ko'rib, buyurtma berib, kartam bilan to'lamoqchiman, chunki keyin tayyor buyurtmani olib ketmoqchiman.
- Men do'kon egasi sifatida botga mahsulotni rasm va narx bilan qo'shmoqchi va narxni o'zgartirmoqchiman, chunki sayt yoki dasturchi kerak bo'lmasin.
- Men do'kon egasi sifatida yangi buyurtma haqida botda xabar olmoqchiman.
- Men markaz admini sifatida yangi do'konni qo'shib, unga bot kirishini bermoqchiman.
- Men markaz admini sifatida aksiya e'lon qilmoqchiman, chunki u saytda darrov ko'rinsin.

## 5. Funksional talablar
Muhimlik: Must = v1 da bo'lishi shart; Should = muddat yetsa; Could = keyingi versiya.
Tartib raqami (Build tartibi) brainstorm/03 dagi tavsiyaga mos.

| ID | Talab | Muhimlik | Build tartibi |
|---|---|---|---|
| F1 | Do'konlar katalogi: kategoriyalar (erkaklar, ayollar, bolalar kiyimi, oyoq kiyim, kosmetika va h.k.) | Must | 1 |
| F2 | Do'kon sahifasi: nomi, logotip, nima sotadi, qisqa ta'rif, qavat, ish vaqti, telefon, Telegram bot/kanal havolasi | Must | 1 |
| F3 | Qidiruv: do'kon nomi, kategoriya, mahsulot turi bo'yicha | Must | 1 |
| F4 | Interaktiv qavat xaritasi: qavatlarni almashtirish, do'konni bosish, tanlangan do'kon qizil nuqta bilan | Must | 2 |
| F5 | Admin dashboard: do'konlar, kategoriyalar, qavat/xarita joylari, aksiyalar CRUD | Must | 3 |
| F6 | Admin do'konni qo'shadi va unga botga kirish beradi (kod yoki havola) | Must | 3 |
| F7 | Aksiyalar va yangiliklar bo'limi (markaz va do'kon aksiyalari) | Must | 4 |
| F8 | Bosh sahifa: premium hero (dron video yoki rasm), markaz haqida, asosiy bo'limlarga yo'l | Must | 4 |
| F9 | Telegram bot (do'kon): mahsulot qo'shish (rasm, nom, narx, tavsif), narxni o'zgartirish, mahsulotni yashirish | Must | 5 |
| F10 | Telegram bot (do'kon): yangi buyurtma xabari, holatini o'zgartirish (qabul qilindi, tayyor, berildi) | Must | 5 |
| F11 | Telegram bot (xaridor): do'kon va mahsulotlarni ko'rish, savat, buyurtma | Must | 6 |
| F12 | Onlayn to'lov: Uzcard, Humo, Visa, Mastercard, Apple Pay, Google Pay (**ASSUMPTION**: demo test rejimida) | Must | 7 |
| F13 | Xaritada marshrut: boshlang'ich nuqtadan do'kongacha yo'l (**ASSUMPTION**: boshlang'ich nuqtani foydalanuvchi tanlaydi, OPEN_QUESTIONS #17) | Should | 8 |
| F14 | Saytdagi do'kon sahifasida botdagi mahsulotlarni ko'rsatish (faqat ko'rish) | Could | — |
| F15 | Admin: buyurtma va savdo statistikasi | Could | — |
| F16 | Alohida web va mobil marketplace ilovasi | Could (keyinroq) | — |

## 6. Nofunksional talablar
- **Responsive:** telefon, planshet, kompyuterda to'liq ishlaydi; markaz ichida telefon asosiy qurilma.
- **Tillar:** o'zbek va rus (sayt va bot); ingliz keyinroq (**ASSUMPTION**, OPEN_QUESTIONS #5).
- **Dizayn:** zamonaviy, minimalistik, ko'zni chalg'itmaydigan, premium.
- **Tezlik:** mobil internetda bosh sahifa tez ochiladi; katta video sahifani sekinlashtirmasligi kerak.
- **Xavfsizlik:** to'lov ma'lumotlari saytda yoki botda saqlanmaydi (to'lov provayderi orqali);
  admin panelga faqat avtorizatsiya bilan; formalar va ochiq endpointlarda rate limiting.
- **SEO:** do'kon va aksiya sahifalari qidiruv tizimlarida topilishi kerak.
- **Accessibility:** rang kontrasti, klaviatura bilan foydalanish, rasmlarda alt matn.
- **"Xalqaro standart"** aniq nima ekanini buyurtmachi aytmagan (OPEN_QUESTIONS #5); hozircha yuqoridagilar shu deb olinadi (**ASSUMPTION**).

## 7. Doiradan tashqari (Out of scope, v1)
- Alohida web va mobil marketplace ilovasi.
- Yetkazib berish; v1 da faqat do'kondan olib ketish (**ASSUMPTION**, OPEN_QUESTIONS #15).
- Do'konlarga avtomatik pul taqsimlash va komissiya (**ASSUMPTION**, OPEN_QUESTIONS #16).
- Haqiqiy ichki joylashuvni aniqlash (GPS, Bluetooth beacon).
- Ingliz tili.
- Haqiqiy professional suratga olish va dron video (demo uchun stock media).

## 8. Ekranlar / sahifalar ro'yxati
**Sayt:** Bosh sahifa · Do'konlar (kategoriyalar, filtr, qidiruv) · Do'kon sahifasi · Xarita (qavatlar, marshrut) · Aksiyalar · Aksiya sahifasi · Markaz haqida / kontaktlar.
**Admin dashboard:** Kirish · Do'konlar · Kategoriyalar · Xarita joylari · Aksiyalar · Bot kirishlari.
**Telegram bot:** Do'kon menyusi (mahsulotlar, buyurtmalar) · Xaridor menyusi (do'konlar, savat, buyurtmalarim, to'lov).

## 9. Texnik yo'nalish (Faza 3 da to'ldiriladi)
Batafsil: `ARCHITECTURE.md`, `decisions.md`.

## 10. Xavf va taxminlar
| Xavf | Ta'siri | Yumshatish |
|---|---|---|
| Hajm 1–2 haftaga katta (sayt + admin + bot marketplace + to'lov + marshrut) | Muddatga ulgurmaslik | Build tartibi bo'yicha borish; F12–F13 soddalashtirilishi yoki keyinga o'tishi mumkin |
| To'lov provayderi bilan ulanish uchun yuridik shaxs va merchant shartnoma kerak | Haqiqiy to'lov ishlamasligi | Demo test rejimida; Research fazasida provayderlar o'rganiladi |
| Talablar rahbariyat tomonidan tasdiqlanmagan | Ish keraksiz bo'lib chiqishi | Asosiy taxminlar OPEN_QUESTIONS da, PRD da ASSUMPTION |
| Marshrut uchun qavat rejalari yo'q | Xarita va marshrut demo darajasida | Soxta qavat rejasi, keyin haqiqiysi bilan almashtiriladi |

Asosiy taxminlar (**ASSUMPTION**): "to'lov moslashgan" = onlayn to'lov + responsive (dasturchi talqini);
marketplace Telegram bot ichida; v1 da faqat olib ketish; to'lov demo test rejimida; tillar uz/ru;
barcha ma'lumotlar demo.
