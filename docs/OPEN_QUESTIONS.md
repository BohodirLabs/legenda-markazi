# Ochiq savollar va kutilayotgan qarorlar

> Loyiha to'xtab qolmasligi uchun AI ba'zan biror narsani **taxmin qiladi**. Bu taxminlar yo'qolmasligi kerak:
> har biri shu yerga yoziladi, kim hal qilishi kerakligi bilan — **buyurtmachi** (stakeholder) yoki **dasturchi** (siz).
> Qaror qabul qilingach: holat `hal qilindi`, javob yoziladi va qaror `decisions.md` ga ko'chiriladi.
>
> 2026-12-13: buyurtmachining TZ v1.0 (`projects/mall-portal/inputs/04-texnik-topshiriq.md`) ko'p savollarga javob berdi.

| # | Savol | Kim hal qiladi | Hozircha nima taxmin qilindi | Nega muhim | Holat | Javob |
|---|---|---|---|---|---|---|
| 1 | "to'lov moslashgan" degani nima: onlayn to'lovmi yoki "to'liq moslashgan" (responsive)? | buyurtmachi | Dasturchi: ikkalasi ham | To'lov doira va xavfsizlikni oshiradi | hal qilindi (TZ) | Responsive MVP da shart; onlayn to'lov 3-bosqichda (Click/Payme, huquqiy tekshiruvdan keyin) |
| 2 | Marketplace birinchi versiyada kerakmi? | buyurtmachi | Dasturchi: v1 da Telegram bot ichida | MVP hajmi | hal qilindi (TZ; dasturchi #18 da tasdiqladi) | MVP da yo'q; "tasdiqlangan iqtisodiyotsiz kiritilmasin"; buyurtma/bron 3-bosqich |
| 3 | Do'konlar ma'lumotni bot orqali yangilaydimi? | buyurtmachi | Dasturchi: ha | Bot ish hajmi | hal qilindi (TZ) | Ha: ijarachi bot yoki kabinet orqali mahsulot, narx, aksiya qo'shadi; admin tasdig'i #25 da bekor qilindi |
| 4 | Nechta qavat va do'kon bor? Qavat rejalari bormi? | buyurtmachi | Demo ma'lumot; TZ tavsiyasi bo'yicha pilot: 1 qavat, 10–15 do'kon | Xarita va baza | ochiq (TZ ham so'raydi) | |
| 5 | Qaysi tillar? | buyurtmachi | uz, ru | Kontent hajmi | hal qilindi (TZ) | O'zbek (lotin va kirill bo'yicha qidiruv) va rus |
| 6 | Kontentni kim yangilaydi? | buyurtmachi | Ikkalasi ham | Rollar | hal qilindi (TZ) | Rollar: superadmin, kontent-menejer, ijarachi, analitik |
| 7 | Aksiyalar markazdanmi yoki do'konlardanmi? | buyurtmachi | — | Aksiya egasi | hal qilindi (TZ) | Har bir aksiya qaysi do'konga tegishli ekani ko'rsatiladi; muddat o'tsa avtomatik yopiladi |
| 8 | Referens qilingan boshqa savdo markazi sayti qaysi? | buyurtmachi | Research da o'xshash saytlar o'rganiladi | Xarita kutilmasi | ochiq | |
| 9 | Professional rasm va dron videosi bormi? | buyurtmachi | Demo uchun stock media | Dizayn | ochiq (TZ: "haqiqiy fotosuratlar" kerak, lekin hali berilmagan) | |
| 10 | Byudjet, muddat, domen/hosting kimda? | buyurtmachi | Portfolio: bepul hosting, 1–2 hafta | Stack, deploy | qisman (TZ) | Domen, kod, repo, baza buyurtmachi egaligida; byudjet va sana hali ochiq |
| 11 | Muvaffaqiyat qanday o'lchanadi? | buyurtmachi | — | Metrikalar | hal qilindi (TZ) | Qidiruv → kartochka, kartochka → aloqa bosish, aksiya ko'rish, QR o'tishlar, to'liq kartochkalar ulushi, xarita xatolari |
| 12 | Onlayn to'lov nima uchun? | dasturchi, buyurtmachi | Dasturchi: mahsulot xaridi | To'lov ob'ekti | hal qilindi (TZ) | MVP da to'lov yo'q (3-bosqich) |
| 13 | Ijarachi o'zgarishini kim tasdiqlaydi? | buyurtmachi | AI: oldindan moderatsiya yo'q | Kontent sifati | hal qilindi (TZ) | TZ: admin tasdig'idan keyin chiqadi; tarix saqlanadi. Dasturchi 2026-12-15 da o'zgartirdi: tasdiq yo'q (#25) |
| 14 | Qaysi funksiyalar birinchi? | dasturchi | AI tavsiyasi (brainstorm/03) | Muddat | hal qilindi | TZ MVP + marshrut Should (PRD v0.2, #18); aniq tartib STAGES.md da (Faza 3) |
| 15 | Yetkazib berish kerakmi? | buyurtmachi | Faqat olib ketish | Logistika | hal qilindi (TZ) | 3-bosqich |
| 16 | Kelajakdagi onlayn sotuvda sotuvchi kim (do'kon yoki markaz)? | buyurtmachi | Bu MVP ga ta'sir qilmaydi | To'lov va yuridik shartnoma | ochiq (TZ ham so'raydi) | |
| 17 | Marshrut qayerdan boshlanadi? | buyurtmachi | Foydalanuvchi tanlaydi | Indoor joylashuv | hal qilindi (TZ) | 2-bosqich: kirish, lift, eskalator yonidagi QR kod "Siz shu yerdasiz" |
| 18 | Marketplace, to'lov va marshrut: TZ ga amal qilamizmi yoki brainstormdagi kengroq doirani saqlaymizmi? | dasturchi | AI: TZ ga amal qilish, marshrut "Should" | Butun loyiha hajmi | hal qilindi (dasturchi, 2026-12-13) | TZ MVP + xaritada marshrut "Should"; marketplace va to'lov 3-bosqich, QR 2-bosqich |
| 19 | 2FA, 99.5% mavjudlik, kunlik backup, CSV import portfolio demo uchun to'liq kerakmi? | dasturchi | ASSUMPTION: 2FA va CSV import qilinadi; 99.5% SLA va backup DEPLOY.md da reja sifatida | 1–2 hafta muddat | hal qilindi (dasturchi, 2026-12-15) | Taxmin tasdiqlandi: 2FA va CSV import quriladi; 99.5% SLA va backup DEPLOY.md da reja |
| 20 | «Poytaxt» haqiqiy nommi? Topshiriq qoidasi o'ylab topilgan nom ishlatishni so'raydi | dasturchi | ASSUMPTION: TZ dagi nom o'zi o'ylab topilgan, uni ishlatamiz | Maxfiylik | hal qilindi (dasturchi, 2026-12-15) | Nom almashtirildi: «Legenda Mall». TZ va tarix yozuvlarida eski nom qoladi |
| 21 | Production baza O'zbekistondagi serverda bo'lishi shartmi (shaxsiy ma'lumotlarni lokalizatsiya qilish qonuni, RESEARCH 2.5)? | buyurtmachi (yurist bilan) | ASSUMPTION: portfolio demo xorijiy bepul hostingda, faqat o'ylab topilgan ma'lumot bilan | Hosting tanlovi va huquqiy xavf | ochiq | |
| 22 | AI yozgan kartochka matni va AI yaratgan rasmlar qabul qilinadimi? | buyurtmachi | ASSUMPTION: demo da AI matn va AI demo rasmlar ishlatiladi ("demo" deb belgilanadi); haqiqiy loyihada AI faqat qoralama yozadi va ijarachi suratini tozalaydi, ijarachining o'zi tekshirib tasdiqlaydi | TZ "haqiqiy fotosuratlar" so'raydi; halollik | ochiq | |
| 23 | Telegram bot bepul ($0) qayerda va qanday ishlaydi: Render Free da webhook, serverless webhook (Vercel / Cloudflare) yoki ping bilan (RESEARCH 3.5)? | dasturchi | Taxmin yo'q, faqat ma'lumot yig'ildi | Bot birinchi xabarga qancha tez javob berishi | ochiq | |
| 24 | Bosh sahifada avval nima ko'rinadi, ijarachi mahsulotlari qayerda ko'rinadi (TZ da mahsulot qo'shish MVP da, tovar katalogi 2-bosqichda)? | dasturchi | Mahsulotlar do'kon sahifasida | Sahifalar tuzilishi | hal qilindi (dasturchi, 2026-12-15) | Avval markaz suratlari va atmosferasi, keyin menyu: katalog, kategoriyalar, qidiruv, do'kon sahifasi. Har bir ijarachi mahsuloti o'z do'koni sahifasi ichida. Kelajakda: sahifa ichida kategoriyalar, kirganda avval aksiya mahsulotlari (F19) |
| 25 | Ijarachi narx yoki boshqa ma'lumotni o'zgartirsa, admin tasdig'i kerakmi? (TZ 5: hamma o'zgarish tasdiqdan o'tadi; ovozli xabar 2: do'kon o'zi yangilaydi) | dasturchi | ASSUMPTION: admin noto'g'ri kontentni keyin yashira oladi; jurnal MVP dan boshlab yoziladi | Narx eskirib qolishi yoki xato narx | hal qilindi (dasturchi, 2026-12-15) | Hech qaysi o'zgarish uchun tasdiq kerak emas. Kelajakda hamma o'zgarish adminga yozib boriladi |
| 26 | Xaritada do'kon qanday ajratiladi: qizil belgi (ovozli xabar 1) yoki zonani ranglash (TZ 2 va 3)? | dasturchi | Qizil belgi asosiy | TZ qabul mezoni | hal qilindi (dasturchi, 2026-12-15) | Ikkalasi birga. Xaridor yetib borgach "Keldim" tugmasini bosadi: ajratish o'chadi va do'kon sahifasi ochiladi |
| 27 | Sayt matni qaysi til va yozuvda? | dasturchi | — | Kontent hajmi | hal qilindi (dasturchi, 2026-12-15) | O'zbek lotin va rus, istalgan payt almashtiriladi; ingliz tili kelajakda |
| 28 | Vaqt yetmasa nima qoldiriladi? | dasturchi | — | 1–2 hafta muddat | hal qilindi (dasturchi, 2026-12-15) | Avval marshrut, keyin 2FA (#19 ni 2FA bo'yicha yumshatadi). Maqsad: ishlaydigan demo ko'rsatish |
