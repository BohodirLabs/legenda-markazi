# Ochiq savollar va kutilayotgan qarorlar

> Loyiha to'xtab qolmasligi uchun AI ba'zan biror narsani **taxmin qiladi**. Bu taxminlar yo'qolmasligi kerak:
> har biri shu yerga yoziladi, kim hal qilishi kerakligi bilan — **buyurtmachi** (stakeholder) yoki **dasturchi** (siz).
> Qaror qabul qilingach: holat `hal qilindi`, javob yoziladi va qaror `decisions.md` ga ko'chiriladi.

| # | Savol | Kim hal qiladi | Hozircha nima taxmin qilindi | Nega muhim | Holat | Javob |
|---|---|---|---|---|---|---|
| 1 | "to'lov moslashgan" degani nima: saytda onlayn to'lov kerakmi yoki bu "to'liq moslashgan" (responsive) degan gapmi? | buyurtmachi | ASSUMPTION (dasturchi, 2026-12-13): ikkalasi ham: onlayn to'lov (Uzcard, Humo, Apple Pay, Google Pay, Visa, Mastercard) va responsive | To'lov qo'shilsa doira va xavfsizlik talablari keskin oshadi | ochiq | |
| 2 | Marketplace (mahsulot katalogi, savat, buyurtma) birinchi versiyada kerakmi yoki keyinroqmi? | buyurtmachi | ASSUMPTION (dasturchi): v1 da marketplace Telegram bot ichida; alohida web/mobil ilova keyinroq | MVP hajmini belgilaydi | ochiq | |
| 3 | Do'konlar mahsulot/narxlarni Telegram bot orqali joylashi birinchi versiyada kerakmi? | buyurtmachi | ASSUMPTION (dasturchi): ha; do'kon bot orqali sotadi, admin dashboard orqali qo'shiladi | Bot alohida tizim, ish hajmi katta | ochiq | |
| 4 | Savdo markazida nechta qavat va nechta do'kon bor? Qavat rejalari (chizmalar) bormi? | buyurtmachi | Demo uchun soxta ma'lumot yaratiladi | Xarita va ma'lumotlar bazasi shunga bog'liq | ochiq | |
| 5 | Sayt qaysi tillarda bo'lishi kerak ("xalqaro standart")? | buyurtmachi | ASSUMPTION (dasturchi): o'zbek va rus; ingliz keyinroq | Har bir til kontent va dizaynni ko'paytiradi | ochiq | |
| 6 | Kontentni (do'konlar, aksiyalar, yangiliklar) kim yangilaydi: markaz admini, har bir do'kon, yoki ikkalasi? | buyurtmachi | ASSUMPTION (dasturchi): ikkalasi ham (markaz admini va do'konlar) | Admin panel va rollar kerakligini belgilaydi | ochiq | |
| 7 | Aksiyalar faqat markaz tomonidanmi yoki do'konlarning chegirmalari hammi? | buyurtmachi | Hali taxmin yo'q | Aksiya kim tomonidan va qanday tasdiqlanishi | ochiq | |
| 8 | Referens qilingan boshqa savdo markazi sayti qaysi? Xaritada nima yoqqan? | buyurtmachi | Research fazasida o'xshash saytlar o'rganiladi | Xarita dizaynining kutilmasi | ochiq | |
| 9 | Professional rasm va dron videosi bormi yoki suratga olish kerakmi? | buyurtmachi | Demo uchun bepul stock media | Dizayn va sahifa tezligi | ochiq | |
| 10 | Byudjet, muddat va saytning domeni/hostingi kimda bo'ladi? | buyurtmachi | Portfolio uchun bepul hosting, 1–2 hafta | Stack va deploy tanlovi | ochiq | |
| 11 | Muvaffaqiyat qanday o'lchanadi (tashrif soni, do'konga qo'ng'iroqlar, xaritadan foydalanish)? | buyurtmachi | Hali taxmin yo'q | PRD dagi metrikalar | ochiq | |
| 12 | Marketplace bo'lmasa, onlayn to'lov nima uchun: mahsulot buyurtmasi, sovg'a sertifikati, xizmat (parking, tadbir chiptasi)? | dasturchi, keyin buyurtmachi | Mahsulot xarid qilish (bot marketplace) | To'lovsiz ob'ekt bo'lsa funksiya ma'nosiz | hal qilindi (dasturchi; buyurtmachi tasdig'i kerak) | Mahsulot xaridi uchun |
| 13 | Do'kon bot orqali nima qila oladi (mahsulot, narx, aksiya?) va uni kim tasdiqlaydi (moderatsiya)? | dasturchi, keyin buyurtmachi | ASSUMPTION: do'kon bot orqali mahsulot va narxni o'zi boshqaradi; admin dashboard orqali do'konni qo'shadi va kerak bo'lsa bloklaydi; oldindan moderatsiya yo'q | Noto'g'ri yoki nomaqbul kontent saytga chiqib ketmasligi uchun | ochiq | |
| 14 | 1–2 haftaga hammasi sig'masa, qaysi funksiyalar birinchi navbatda? | dasturchi | AI tavsiyasi: brainstorm/03 dagi 8 bandli tartib | Muddatga ulgurish | hal qilindi (dasturchi AI tavsiyasini so'radi) | brainstorm/03 |
| 15 | Bot orqali buyurtma: xaridor do'kondan o'zi olib ketadimi yoki yetkazib berish ham kerakmi? | buyurtmachi | ASSUMPTION: v1 da faqat olib ketish (pickup) | Yetkazish logistika va narx qo'shadi | ochiq | |
| 16 | Marketplace dan pul kimga tushadi: har bir do'konning o'z hisobigami yoki markaz orqali (komissiya)? | buyurtmachi | ASSUMPTION: demo uchun test rejimidagi bitta to'lov hisobi | To'lov provayderi va yuridik shartnoma shunga bog'liq | ochiq | |
| 17 | Marshrut qayerdan boshlanadi: kirish eshigidan, xaritada tanlangan joydan, yoki QR kod orqali "siz shu yerdasiz"? | buyurtmachi | ASSUMPTION: foydalanuvchi boshlang'ich nuqtani (kirish yoki do'kon) o'zi tanlaydi | Indoor joylashuvni aniqlash (GPS ichkarida ishlamaydi) | ochiq | |
