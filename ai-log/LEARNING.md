# Bilim bo'shliqlari jurnali (Learning log)

> AI siz so'ramagan texnik qaror qilganda yoki siz bilmagan narsa chiqqanda shu yerga yozadi.
> Bu fayl portfoliongizning eng qimmatli qismi: u nimani **o'rganganingizni** ko'rsatadi.
> `savol` buyrug'i bilan `needs review` mavzulari bo'yicha o'zingizni tekshiring.

<!-- Format:
## YYYY-MM-DD — <Mavzu> (masalan: SQLite va PostgreSQL)
- **Faza / stage:**
- **Qaror / vaziyat:** nima bo'ldi
- **Nega:** oddiy tilda tushuntirish
- **Muqobil:** nima tanlanmadi va qachon u yaxshiroq bo'lardi
- **Tekshiruv savoli:** ...
- **Holat:** needs review | understood
-->

## 2026-12-26 — Limitni nima bo'yicha sanash: chat yoki odam
- **Faza / stage:** 4 (Stage 5 dan keyin, xavfsizlik tekshiruvi)
- **Qaror / vaziyat:** Webhook limiti `chat.id` bo'yicha sanaydi. Shaxsiy chatda bu odamning o'zi, guruhda esa guruh. Sinovda bitta odam 10 ta guruhdan daqiqada 300 ta xabarni o'tkazdi.
- **Nega:** Hujumchi limit kalitini (guruh) bepul ko'paytira olsa, limit uni to'xtatmaydi. Kalit ko'paytirish qiyin narsa bo'lishi kerak.
- **Muqobil:** `from.id` bo'yicha sanash yoki guruh xabarlarini bazaga tegmasdan tashlab yuborish (bot guruhda baribir jim).
- **Tekshiruv savoli:** Bitta odamda 5 ta Telegram akkaunt bo'lsa, `from.id` bo'yicha limit yetadimi? Yana qanday limit kerak bo'lardi?
- **Holat:** needs review

## 2026-12-25 — Kirish tekshiruvi va rate limit: ikkita boshqa himoya
- **Faza / stage:** 4 (Stage 5, xavfsizlik tekshiruvi)
- **Qaror / vaziyat:** Webhook siri begonani to'xtatadi, lekin botga ko'p yozayotgan haqiqiy foydalanuvchini to'xtatmaydi. DRF dagi 120/daqiqa limiti ham bu yerda ishlamaydi: webhook oddiy Django view.
- **Nega:** Sir "bu Telegrammi?" degan savolga javob beradi, limit esa "bu odam juda ko'p so'rayaptimi?" degan savolga. Hamma xabar Telegram serverlaridan keladi, shuning uchun limit IP bo'yicha emas, `chat_id` bo'yicha bo'lishi kerak.
- **Muqobil:** IP bo'yicha limit: oddiy API da to'g'ri, bu yerda esa hamma foydalanuvchini birdan bloklardi.
- **Tekshiruv savoli:** Nega webhook'da IP bo'yicha limit qo'ysak, bitta spamchi tufayli hamma zarar ko'radi?
- **Holat:** needs review

## 2026-12-25 — Javobni webhook ichida qaytarish va uni saqlab qo'yish
- **Faza / stage:** 4 (Stage 5)
- **Qaror / vaziyat:** Bot Telegram ga alohida so'rov yubormaydi: javobni (`sendMessage`) webhook javobining o'zida JSON qilib qaytaradi. Shu javob bazada `update_id` bilan saqlanadi.
- **Nega:** Serverda bot tokeni bo'lmasa, uni o'g'irlab ham bo'lmaydi. Javob yo'lda yo'qolsa, Telegram xabarni qayta yuboradi: biz ishni takrorlamaymiz, saqlangan javobni qaytaramiz. To'lov tizimlarida ham shu usul bor ("idempotency key").
- **Muqobil:** Har javob uchun Telegram API ga so'rov: bir nechta xabar yoki rasm yuborish uchun kerak bo'ladi, lekin token va qo'shimcha kutish vaqti bilan.
- **Tekshiruv savoli:** Bot foydalanuvchi yozmasdan turib o'zi xabar yubormoqchi bo'lsa, nega bu usul yetmaydi?
- **Holat:** needs review

## 2026-12-24 — Sync va async: nega bot kutubxonasi deploy usuliga bog'liq
- **Faza / stage:** 4 (Stage 5, tadqiqot)
- **Qaror / vaziyat:** Bot kutubxonasi tanlanmoqda (RESEARCH 3.6). aiogram va python-telegram-bot **async** (asyncio), bizning Django esa gunicorn + **WSGI** da **sync** ishlaydi. Tavsiya: kutubxonasiz, to'g'ridan Bot API ga oddiy HTTPS so'rov.
- **Nega:** Sync kod bitta ishni tugatmaguncha keyingisiga o'tmaydi; async kod kutayotganda (tarmoq) boshqa ishni bajaradi, lekin buning uchun doim aylanib turadigan "event loop" kerak. WSGI serverda bunday doimiy loop yo'q: async kutubxonani har so'rovda noldan ishga tushirish kerak bo'ladi. Bizning bot sekundiga bir nechta xabar oladi — async ning foydasi bu yerda sezilmaydi, murakkabligi esa sezilarli.
- **Muqobil:** aiogram (tayyor router va holatlar; ko'p bosqichli dialog uchun), PTB + ASGI/uvicorn (butun backend async ga o'tganda).
- **Tekshiruv savoli:** Agar bot sekundiga 1000 ta xabar olsa, qaysi yo'l yaxshiroq bo'lardi va nega?
- **Holat:** needs review

## 2026-12-24 — Jonli xatoni o'lchab topish: taxmin emas, dalil
- **Faza / stage:** 4 (Stage 4, jonli 10-tekshiruv)
- **Qaror / vaziyat:** Admin da saqlangan narx saytda 15–30 daqiqada chiqardi. Xato zanjir bo'ylab bo'g'inma-bo'g'in qidirildi: (1) API yangi narxni beradimi — ha; (2) saytdagi sahifa qayta yaratilyaptimi — `Age` sarlavhasi to'xtamay o'sdi, demak yo'q; (3) Django xabar yuboryaptimi — Render logi: avval `unknown url type: [https` (URL ga Markdown havola joylangan), tuzatilgach `HTTP Error 401` (Vercel dagi sir mos emas yoki redeploy qilinmagan). Sir ikkala tomonda qayta o'rnatilib, Vercel redeploy qilingach, narx bir necha soniyada chiqdi (`Age: 37`).
- **Nega:** Har bir qadam bitta savolga "ha/yo'q" javob beradi va gumon qilinayotgan joyni ikki barobar toraytiradi. Xato matni (log) eng qimmatli dalil. Vercel env o'zgaruvchisi faqat keyingi deploydan keyin ishlaydi. Ikkita Vercel loyihasi (`legenda-mall`, `legenda-markazi`) chalkashlik keltirdi.
- **Muqobil:** Kodni "balki shu yerda" deb o'zgartirib ko'rish — kod to'g'ri edi, bu vaqtni yo'qotib, yangi xato qo'shardi.
- **Tekshiruv savoli:** 401 xatosi bizga URL haqida nima dedi? (Ishora: `unknown url type` dan farqi.)
- **Holat:** understood (2026-12-24: "URL ga ulandi, lekin kalitlar to'g'ri kelmadi" — to'g'ri: 401 server javob berganini, ya'ni manzil to'g'ri ekanini bildiradi)

## 2026-12-22 — Idempotentlik: bir xil xabar ikki marta kelsa ham bir marta bajariladi
- **Faza / stage:** 4 (Stage 5)
- **Qaror / vaziyat:** Bot webhook'i har `update_id` ni bazaga yozadi. Shu raqam yana kelsa, 200 qaytaradi, lekin ishni takrorlamaydi. Yozuv va ish bitta tranzaksiyada.
- **Nega:** Telegram vaqtida 200 olmasa, xabarni qayta yuboradi (Render uyg'onayotganda shunday bo'ladi). Himoyasiz foydalanuvchi ikkita javob olardi. Bitta tranzaksiya: ish yiqilsa, "bajarildi" belgisi ham bekor bo'ladi va qayta kelgan xabar bajariladi. Takrorlansa ham natijasi o'zgarmaydigan amal **idempotent** deyiladi.
- **Muqobil:** Raqamlarni xotirada saqlash: tezroq, lekin server uxlasa yo'qoladi va ikki worker bir-birinikini ko'rmaydi.
- **Tekshiruv savoli:** "Bajarildi" yozuvini ishdan oldin alohida saqlasak va ish yiqilsa, foydalanuvchining xabari nima bo'ladi?
- **Holat:** understood (2026-12-25, savol: "Telegram xabarni ikki marta yuborsa, bot qanday taniydi?" Javob: "update_id ni eslab qoladi, ikkinchi marta kelsa o'tkazib yuboradi" — to'g'ri; qo'shimcha: raqam bazada saqlanadi, takrorga saqlangan javob qaytadi)

## 2026-12-22 — Fayl yuklash xavfsizligi: nomga emas, mazmunga ishonish
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** 5 ta rasm maydonining hammasiga bitta validator qo'yildi: haqiqiy turi JPG, PNG yoki WebP, hajmi 5 MB gacha, kengaytmasi mazmuniga mos. Faqat yangi yuklangan fayl tekshiriladi.
- **Nega:** Fayl nomi va `Content-Type` ni yuboruvchi o'zi yozadi: `virus.html` ni `photo.png` deb nomlash bir soniyalik ish. Shuning uchun Pillow faylning ichini o'qib, haqiqiy formatini aytadi. Hajm chegarasi bo'lmasa, bitta odam diskni to'ldirib qo'yishi mumkin. Eski fayl qayta tekshirilmaydi, chunki Render Free deploydan keyin yuklangan fayllarni yo'qotadi: tekshirsak, ijarachi faqat narxni o'zgartirganda ham 500 xato olardi.
- **Muqobil:** Faqat kengaytmani tekshirish (aldash oson); har rasmni serverda qayta siqish (xavfsizroq va yengilroq rasm beradi, lekin bepul serverga og'ir).
- **Tekshiruv savoli:** Nega brauzer yuborgan `Content-Type: image/png` ga ishonib bo'lmaydi?
- **Holat:** needs review

## 2026-12-21 — Webhook bilan kesh yangilash: signal, `on_commit`, stale-while-revalidate, sirni xavfsiz solishtirish
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** Admin da saqlanganda Django `post_save`/`post_delete` signallari kerakli teglarni yig'adi va tranzaksiya commit bo'lgach saytga bitta `POST /api/revalidate` yuboradi (maxfiy kalit bilan). Sayt `revalidateTag(tag, "max")` chaqiradi.
- **Nega:** **Webhook** — bir tizim boshqasiga "voqea bo'ldi" deb HTTP orqali xabar beradi; so'rab turish (polling) kerak emas. **Signal** — model saqlanganda Django o'zi chaqiradigan funksiya: admin, bot yoki skript — qayerdan saqlansa ham ishlaydi. **`on_commit`** — xabar faqat ma'lumot bazaga yozilib bo'lgach ketadi; aks holda sayt hali saqlanmagan (yoki bekor qilingan) ma'lumotni so'rab, eski narxni yana keshlab qo'yishi mumkin edi. **Stale-while-revalidate ("max")** — keyingi mehmon eski nusxani darhol oladi, yangisi orqada tayyorlanadi; Render uxlab yotsa ham sahifa ochiladi. **Sirni solishtirish** — oddiy `===` birinchi farq qilgan harfda to'xtaydi; vaqtni o'lchab sirni harfma-harf topish mumkin ("timing attack"), shuning uchun xeshlab, `timingSafeEqual` bilan solishtiriladi.
- **Muqobil:** `{ expire: 0 }` (har doim yangi, lekin mehmon Render uyg'onishini kutadi); navbat (Celery) — bepul tarifda worker yo'q.
- **Tekshiruv savoli:** Agar webhook `on_commit` siz, `post_save` ichida darhol yuborilsa, qanday xato bo'lishi mumkin?
- **Holat:** needs review

## 2026-12-21 — Aksiya sahifasi: mavjud ro'yxatdan topish, URL dagi id ni qat'iy tekshirish, bezak rasmga `alt=""`
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** `/promotions/<id>` sahifasi yangi API so'ramaydi: keshdagi aksiyalar ro'yxatidan `findPromotion` bilan topadi. Id faqat `^[1-9]\d{0,9}$` bo'lsa qabul qilinadi. Banner rasmi `alt=""`, chunki uning ostida sarlavha bor. Tugagan aksiya — o'z 404 sahifasi (`promotions/not-found.tsx`).
- **Nega:** Ma'lumot allaqachon bor va keshlangan: Render uxlab yotsa ham sahifa ochiladi, backend kodi ko'paymaydi. URL — tashqaridan keladigan matn: `Number("1e1")` = 10, `Number(" 12")` = 12, shuning uchun avval qat'iy shablon bilan tekshiramiz ("outside text is data"). `alt` matni rasmni ko'rmaydigan odam uchun; sarlavha takrorlansa, ekran o'quvchi uni ikki marta o'qiydi, shuning uchun bezak rasmga bo'sh `alt` beriladi. Next.js `notFound()` eng yaqin `not-found.tsx` ni ko'rsatadi, shuning uchun bo'limga o'z matnini qo'yish mumkin.
- **Muqobil:** Alohida `GET /promotions/<id>` endpoint (faqat tugagan aksiyalarni ham ko'rsatish kerak bo'lsa); `parseInt(id)` (`"12abc"` ni 12 deb qabul qiladi).
- **Tekshiruv savoli:** Nega `findPromotion` ga `"12abc"` berilsa, `parseInt` bilan 12-aksiya ochilib qolishi yomon? Bitta sabab ayting.
- **Holat:** needs review

## 2026-12-21 — Login uchun rate limit: brute force, "lockout" nimani bloklashi kerak, proksi ortidagi IP
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** django-axes 9.1.1: bir xil **login + IP** juftligidan 5 marta noto'g'ri parol kiritilsa, shu juftlik 15 daqiqa bloklanadi (HTTP 429). To'g'ri login xatolar sanog'ini nolga tushiradi. IP `config/client_ip.py` da `X-Forwarded-For` dan, API rate limit dagi `NUM_PROXIES` qoidasi bilan olinadi.
- **Nega:** **Brute force** — parolni ketma-ket taxmin qilish; cheklov bo'lmasa, bot sekundiga o'nlab parol sinaydi. Nimani bloklash muhim: faqat IP bo'yicha bloklansa, savdo markazi Wi-Fi idagi barcha ijarachilar bitta IP da — bir kishining xatosi hammani bloklaydi. Faqat login bo'yicha bloklansa, istalgan odam ataylab ijarachining loginini terib, uni o'z akkauntidan chiqarib qo'yadi ("lockout as a weapon"). Juftlik ikkalasidan ham saqlaydi. Render da `REMOTE_ADDR` — load balancer manzili, hamma uchun bir xil; uni bloklash butun saytni bloklash degani. Shuning uchun haqiqiy IP sarlavhadan, faqat o'zimizning proksilar yozgan qismidan olinadi.
- **Muqobil:** Faqat IP yoki faqat login (yuqoridagi sabablar); admin bloklamaguncha doimiy blok (ko'p qo'lda ish); 2FA (kuchliroq, lekin MVP uchun ortiqcha, keyinroq superadmin uchun o'ylab ko'riladi).
- **Tekshiruv savoli:** Nega blokni faqat login bo'yicha qilmadik? Hujumchi bundan qanday foydalanishi mumkin edi?
- **Holat:** understood (2026-12-21: "login yozib ko'p noto'g'ri parol kiritadi, tizim loginni bloklaydi va egasini ham kiritmaydi" — to'g'ri; aniqlik: hujumchiga parolni topish shart emas, maqsadi aynan egasini tashqarida qoldirish bo'lishi mumkin — bu "lockout as a weapon", ya'ni xizmatdan mahrum qilish)

## 2026-12-21 — Rollar: "eng kam ruxsat" tamoyili va yashirish o'chirishdan yaxshiroq
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** Kontent-menejer guruhi (migratsiya 0005) barcha kontentni ko'radi, qo'shadi, o'zgartiradi va audit jurnalini o'qiydi, lekin foydalanuvchilarni boshqarmaydi va rasmdan boshqa narsani o'chirmaydi. Admin ro'yxatida "Hide selected" / "Show selected" amallari: har biri jurnalga yoziladi, ijarachida bu amallar yo'q.
- **Nega:** **Eng kam ruxsat** (least privilege): har rol faqat ishi uchun kerak narsani oladi. Parol o'g'irlansa ham zarar shu rol bilan cheklanadi: kontent-menejer akkaunti bilan yangi admin yaratib bo'lmaydi. Yashirish qaytariladigan amal (Show), o'chirish esa yo'q; yashirilgan do'kon API dan 404 qaytaradi, lekin tarixi qoladi.
- **Muqobil:** Kontent-menejerni superuser qilish (oddiy, lekin bitta xato yoki o'g'irlangan parol butun tizimni beradi).
- **Tekshiruv savoli:** Kontent-menejer paroli o'g'irlansa, hujumchi nimalarni qila oladi va nimalarni qila olmaydi?
- **Holat:** understood (2026-12-21: "nega o'chirmaydi, faqat yashiradi?" — "xato bo'lsa yoki keyin kerak bo'lsa qaytarib olish mumkin, o'chirilganini qaytarib bo'lmaydi" — to'g'ri; qo'shimcha: tarix va audit jurnalidagi bog'lanishlar ham saqlanadi. Yuqoridagi savol (parol o'g'irlansa) hali so'ralmadi)

## 2026-12-21 — Audit jurnali: "faqat qo'shiladi", eski qiymat saqlashdan oldin olinadi
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** Yangi `audit` app: `AuditLog` (har o'zgargan maydon uchun bitta qator: kim, qachon, qaysi obyekt va do'kon, maydon, eski va yangi qiymat). Admin saqlaganda (`save_model`), do'kon sahifasidagi jadvaldan saqlaganda (`save_formset`) va o'chirganda yoziladi. Jurnalni hech kim, superadmin ham, o'zgartira yoki o'chira olmaydi. 9 test; inline yozish ataylab buzilganda test yiqildi.
- **Nega:** Jurnal ishonchli bo'lishi uchun faqat qo'shiladi ("append-only"): agar uni tahrirlab bo'lsa, u isbot bo'la olmaydi. Eski qiymatni **saqlashdan oldin** olamiz: Django forma tekshirilganda obyekt allaqachon yangi qiymatlarni oladi, eski qiymat faqat `form.initial` da qoladi. Foydalanuvchi nomi va obyekt nomi qatorga nusxalanadi, shunda foydalanuvchi yoki do'kon o'chsa ham tarix o'qiladi. Bog'liq maydonlar (kategoriya) raqam emas, nom bilan yoziladi: jurnalni odam o'qiydi.
- **Muqobil:** `django-simple-history` (har model uchun to'liq nusxa jadvali: kuchli, lekin bizga kerakdan ko'p) yoki model signallari (joriy foydalanuvchini bilish uchun "thread-local" global o'zgaruvchi kerak; yashirin va test qilish qiyin).
- **Tekshiruv savoli:** Nega eski qiymatni `super().save_model()` dan **oldin** hisoblaymiz, keyin emas?
- **Holat:** needs review

## 2026-12-20 — Avtorizatsiya: model ruxsati + qator filtri, IDOR va "mutatsiya" bilan testni tekshirish
- **Faza / stage:** 4 (Stage 4)
- **Qaror / vaziyat:** Ijarachi admin panelda faqat o'z do'konini ko'radi. Ikki qatlam: (1) `tenant` guruhiga model ruxsatlari (migratsiya 0004): qaysi **turdagi** narsani ko'radi/o'zgartiradi; (2) `TenantScopedMixin` (`mall/tenancy.py`): shu tur ichida faqat **o'z do'koniga** tegishli qatorlar. 13 test ijarachini "hujumchi" qilib o'ynaydi: ro'yxat, URL dagi boshqa id, qo'lda yuborilgan POST, do'kon tanlagich. Keyin filtr ataylab o'chirildi: 10 test yiqildi, demak testlar haqiqatan himoya qiladi.
- **Nega:** Autentifikatsiya "sen kimsan?" (login), avtorizatsiya "senga nima mumkin?". Faqat model ruxsati bo'lsa, ijarachi `/admin/mall/store/4/change/` deb boshqa do'kon raqamini yozib ocha olardi: bu eng keng tarqalgan xatolardan biri, **IDOR** (Insecure Direct Object Reference) deyiladi. Django admin obyektni `get_queryset()` orqali qidiradi, shuning uchun filtrni shu yerga qo'ysak, boshqa do'kon ijarachi uchun "mavjud emas". Ekranda tugmani yashirish himoya emas: server har so'rovni o'zi tekshirishi kerak (shu sababli POST testi bor). "Mutatsiya" (kodni ataylab buzib, test yiqilishini ko'rish) yashil testning haqiqatan nimanidir tekshirayotganini isbotlaydi.
- **Muqobil:** Alohida kabinet sahifalari (ko'proq kod va ko'proq xato imkoni) yoki `django-guardian` (har obyekt uchun alohida ruxsat qatori; "bitta ijarachi = bitta do'kon" uchun ortiqcha).
- **Tekshiruv savoli:** Agar biz faqat menyudan "Do'konlar" havolasini yashirib, `get_queryset` filtrini qo'ymaganimizda, ijarachi boshqa do'konni qanday ochishi mumkin edi?
- **Holat:** needs review

## 2026-12-20 — Klaviatura: "roving tabindex" va strelkalar bilan yurish
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Xarita zonalari oldin klaviaturadan umuman yopiq edi (`role="button"` bor, `tabIndex` yo'q). Endi butun reja **bitta** Tab to'xtash joyi: faqat bitta zona `tabIndex=0`, qolganlari `-1`. Ichkarida strelkalar yaqin do'konga o'tadi (`nextZone`, 6 test), Enter/Space tanlaydi, zoom qilingan bo'lsa ko'rinish fokusga ergashadi. Fokusda zona chegarasi qalin to'q rangga o'tadi. Chrome'da haqiqiy tugma hodisalari bilan tekshirildi.
- **Nega:** `role="button"` faqat ekran o'quvchiga "bu tugma" deydi; fokus va Enter/Space ni o'zimiz qo'shishimiz kerak (haqiqiy `<button>` buni tekin beradi, lekin SVG ichida `<button>` yo'q). Har zona alohida Tab bo'lsa, 12 do'kondan o'tish uchun 12 marta Tab bosish kerak; 100 do'konli markazda bu imkonsiz. WAI-ARIA "roving tabindex" naqshi: guruhga bitta kirish, ichida strelkalar. `nextZone` yo'nalish bo'yicha masofani 1 marta, yon og'ishni 2 marta hisoblaydi, shuning uchun "o'ngga" qatordagi keyingi do'konni tanlaydi.
- **Muqobil:** Har zona `tabIndex=0` (oddiyroq, lekin ko'p Tab) yoki `aria-activedescendant` (fokus bitta joyda qoladi; ekran o'quvchilarda SVG bilan qo'llab-quvvatlash notekis).
- **Tekshiruv savoli:** Nega strelka bosilganda `event.preventDefault()` chaqiramiz? U bo'lmasa nima bo'lardi?
- **Holat:** understood (2026-12-20: "preventDefault brauzerning sahifani aylantirishini to'xtatadi, strelka faqat xaritada do'kon tanlaydi" — to'g'ri)

## 2026-12-20 — "Stretched link": bitta plitkada ikki havola
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Katalog plitkasi oldin butunlay `<a>` edi. Unga xarita havolasini qo'shish uchun plitka `<article>` bo'ldi: do'kon nomi asosiy havola, uning `::after` qatlami (`after:absolute after:inset-0`) butun plitkani qoplaydi. Qavat belgisi (`1-qavat · A-2`) `relative z-10` bilan shu qatlam ustida turadi va xaritani ochadi. Chrome'da haqiqiy sichqoncha bosishi bilan tekshirildi.
- **Nega:** HTML `<a>` ichida `<a>` bo'lishini taqiqlaydi: brauzer bunday kodni o'zicha "tuzatib", sahifa tuzilishini buzadi, ekran o'quvchi chalkashadi. Stretched link bilan har havola alohida, lekin foydalanuvchi uchun plitkaning istalgan joyini bosish avvalgidek do'kon sahifasini ochadi. Ekran o'quvchi uchun belgi "1-qavat · A-2: xaritada ko'rish" deb o'qiladi (`sr-only` matn).
- **Muqobil:** Plitkani JavaScript `onClick` bilan bosiladigan qilish (havola emas: yangi tabda ochib bo'lmaydi, klaviatura bilan ishlamaydi) yoki plitka ostiga alohida tugma qo'yish (joy ko'p oladi).
- **Tekshiruv savoli:** Qavat belgisidan `relative z-10` ni olib tashlasak, uni bosganda nima ochiladi va nega?
- **Holat:** needs review

## 2026-12-20 — `history.replaceState` va `pushState`: "orqaga" tugmasi nimani ko'rsatadi
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Xaritada do'kon bosilsa, manzil `?store=<slug>` ga **almashtiriladi** (`replaceState`). "Keldim" bosilsa, `?store=` olib tashlanadi, keyin do'kon sahifasi ochiladi. Chrome'ni DevTools protokoli orqali boshqarib tekshirildi: ochish → boshqa do'konni bosish → "Keldim" → orqaga; har qadamda URL va belgi kutilganidek.
- **Nega:** `pushState` tarixga yangi qadam qo'shadi, `replaceState` joriy qadamni almashtiradi. Har bosishda `pushState` qilsak, 5 ta do'kon bosgan odam xaritadan chiqish uchun "orqaga"ni 5 marta bosishi kerak bo'lardi. `replaceState` bilan havola har doim tanlangan do'konni ko'rsatadi (nusxalab yuborsa bo'ladi), tarix esa toza qoladi. "Keldim" dan keyin orqaga qaytilsa, ajratish yo'q: PRD dagi "ajratish o'chadi" shu.
- **Muqobil:** URL ga umuman tegmaslik (oddiyroq, lekin nusxalangan havola noto'g'ri do'konni ochadi) yoki `router.push` (har bosish tarixga yoziladi).
- **Tekshiruv savoli:** Agar do'kon bosilganda `pushState` ishlatganimizda, Passo → Volta → Nota bosib, keyin "orqaga" bossak nima ko'rinardi?
- **Holat:** understood (2026-12-20: "pushState har safar qadam qo'shadi, orqaga eski do'konlarga qaytib yuradi; replaceState tarixni to'ldirmaydi, havola esa to'g'ri do'konni ochadi" — to'g'ri)

## 2026-12-20 — Qizil belgi: geometriya testi, `aria-hidden` va `prefers-reduced-motion`
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Belgi (tomchi shaklidagi pin) SVG `path` bo'lib, uni `pinPath(x, y, size)` sof funksiyasi chizadi: uchi aynan admin bergan nuqtada, boshi tepada. Test uchi shu nuqtada ekanini va shakl undan pastga tushmasligini tekshiradi. Belgi `aria-hidden`, chunki do'kon qayerdaligini yon panel matn bilan aytadi. Tushish animatsiyasi faqat `motion-safe:` bilan ishlaydi.
- **Nega:** Belgining uchi nuqtani ko'rsatadi; agar shakl nuqtaning o'rtasida tursa, "do'kon shu yerda" deyish noaniq bo'ladi. Buni ko'z bilan emas, test bilan ushlab turamiz. Ekran o'quvchi (ko'zi ojizlar uchun) ma'nosiz shaklni o'qimasligi uchun `aria-hidden`. Ba'zi odamlarda harakat bosh aylanishi chaqiradi va ular tizimda "harakatni kamaytirish"ni yoqadi. `motion-safe:` ularga animatsiyani ko'rsatmaydi.
- **Muqobil:** Belgini HTML `div` qilib xarita ustiga qo'yish. Bu holda zoom qilinganda uning joyini o'zimiz hisoblashimiz kerak bo'ladi; SVG ichida u zona bilan birga o'z-o'zidan kattalashadi.
- **Tekshiruv savoli:** Nega belgi SVG ichida chizildi, xarita ustiga qo'yilgan alohida rasm emas?
- **Holat:** needs review

## 2026-12-20 — Zoom: kutubxona tanlash va "scroll tuzog'i"
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Xaritaga `react-zoom-pan-pinch` 4.4.0 qo'shildi (`--save-exact`). Telefonda ikki barmoq bilan, kompyuterda Ctrl + g'ildirak yoki +/− tugmalari bilan zoom qilinadi. `?store=` bilan ochilganda xarita shu do'konga yaqinlashadi (`zoomToElement`). Boshqa qavatga o'tilsa, zoom `key` orqali boshidan boshlanadi.
- **Nega:** Kutubxonani tanlashdan oldin `npm view` bilan tekshirdik: oxirgi versiya, litsenziya (MIT), qaysi React bilan ishlashi (peer), chiqqan sanasi (2 haftadan eski bo'lsa, yangi xatolari allaqachon topilgan bo'ladi). Versiyani aniq qotirdik, toki `npm install` uni o'zicha yangilab yubormasin. Oddiy g'ildirak bilan zoom qilinsa, sichqoncha xarita ustida turganda sahifa pastga aylanmay qoladi ("scroll tuzog'i"). Shuning uchun Ctrl so'raladi; Google Maps ham saytlarga qo'yilganda shunday qiladi.
- **Muqobil:** `svg-pan-zoom` (React emas, holatni qo'lda moslashtirish kerak) yoki o'zimiz yozish (touch hodisalarida xato qilish oson). Kichik loyihada tayyor, ko'p ishlatilgan kutubxona arzonroq.
- **Tekshiruv savoli:** `TransformWrapper` ga `key={floor.number}` nega berildi? U bo'lmasa, 2-qavatga o'tganda nima bo'lardi?
- **Holat:** understood (2026-12-20: "key bo'lmasa TransformWrapper qayta yaratilmaydi, 2-qavat 1-qavatdagi zoom bilan qoladi" — to'g'ri)

## 2026-12-20 — Xarita: sof mantiq alohida, SVG `viewBox` va grid ustunining kengligi
- **Faza / stage:** 4 (Stage 3)
- **Qaror / vaziyat:** Xarita ikkiga bo'lindi: `lib/map.ts` (do'konning qavati va zonasini topish, qaysi qavatni ochish) va `components/FloorMap.tsx` (chizish va bosish). Reja API dagi `width`/`height` dan `viewBox` qilib chiziladi. Telefonda xarita ekrandan chiqib ketmasligi uchun ustun `minmax(0,1fr)` qilindi.
- **Nega:** Sof funksiyani (React siz) brauzersiz test qilish oson va tez: Stage 3 dagi "har bir demo do'kon to'g'ri zonani ko'rsatadi" sharti `lib/map.test.ts` da tekshiriladi. `viewBox` SVG ga o'z koordinatalarini beradi (1000 × 600), `width: 100%` esa uni istalgan ekranga cho'zadi: admin zonani bir marta chizadi, telefon ham, kompyuter ham bir xil ko'rsatadi. Grid ustuni sukut bo'yicha ichidagi kontentdan torroq bo'lolmaydi, `minmax(0,1fr)` unga "torayishga ruxsat" beradi.
- **Muqobil:** Hammasini bitta komponentga yozish (kichik loyihada tezroq, lekin test uchun brauzer kerak bo'ladi). Rejani `<canvas>` da chizish (minglab obyektda tezroq, lekin bosish, klaviatura va ekran o'quvchi uchun hammasini o'zimiz yozishimiz kerak; SVG da `<g role="button">` tayyor).
- **Tekshiruv savoli:** Admin qavat rejasini 2000 × 1200 qilib o'zgartirsa, telefondagi xarita kattalashadimi? Nega?
- **Holat:** needs review

## 2026-12-20 — X-Forwarded-For va proxy zanjiri
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Rate limit 120/min o'rniga ~350/min o'tkazardi. Vaqtinchalik `/debug/client-ip` bilan o'lchadik: so'rov bizgacha 2 ta proxy orqali keladi (Cloudflare, keyin Render load balancer), har biri `X-Forwarded-For` oxiriga oldingi IP ni qo'shadi: `mijoz, cloudflare, render_lb`. `NUM_PROXIES=1` oxirgi IP ni (load balancer) olardi → `NUM_PROXIES=3`.
- **Nega:** Server faqat o'ziga eng yaqin proxy ni ko'radi. Mijoz IP si sarlavha ichida, va qaysi o'rinda turishini **proxy soni** belgilaydi. Mijoz sarlavhani soxtalashtirsa, uning yozgani boshiga tushadi, oxiridan 3-o'rin esa baribir haqiqiy IP. Avval o'lchab, keyin tuzatdik: kechagi ikki taxmin (worker, thread) noto'g'ri chiqqan edi.
- **Muqobil:** Cloudflare `CF-Connecting-IP` sarlavhasi. Ishonchli, lekin maxsus kod kerak va Cloudflare ni chetlab o'tib bo'lmasligini isbotlay olmaymiz.
- **Tekshiruv savoli:** Agar Render yana bitta proxy qo'shsa, `NUM_PROXIES=3` bilan limit kimni hisoblaydi?
- **Holat:** needs review

## 2026-12-19 — Responsive dizayn: breakpoint va mobile-first
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Sayt faqat telefon kengligida (448 px) chiqayotgan edi. Tailwind breakpoint lari qo'shildi: oddiy klass telefon uchun, `md:` 768 px dan (planshet), `lg:` 1024 px dan (kompyuter). Umumiy kenglik `page-container` utility'da (`globals.css`). Menyu telefonda pastda, `md:` dan tepada.
- **Nega:** Mobile-first: avval eng kichik ekran uchun yoziladi, keyin `md:`/`lg:` "kengroq bo'lsa, buni o'zgartir" deydi. Shunda telefon kodi o'zgarmaydi (skrinshot bilan tekshirildi), faqat kengroq ekranlarga qo'shimcha qoida qo'shiladi. Kenglik bitta joyda: keyin o'zgartirish uchun 4 faylni emas, 1 joyni tuzatamiz.
- **Muqobil:** Desktop-first (avval katta ekran, keyin `max-width` bilan kichraytirish) yoki har ekranga alohida komponent. Desktop-first saytning asosiy foydalanuvchisi kompyuterda bo'lsa qulay; bizda mehmonlar asosan telefonda.
- **Tekshiruv savoli:** `grid-cols-2 sm:grid-cols-3 lg:grid-cols-4` 1000 px li planshetda nechta ustun ko'rsatadi va nega?
- **Holat:** understood (2026-12-20: "3 ta" — to'g'ri; 1000 px `sm` (640+) dan katta, `lg` (1024+) dan kichik)

## 2026-12-13 — MVP va funksiyalarni prioritetlash (MoSCoW)
- **Faza / stage:** 1 (Brainstorm)
- **Qaror / vaziyat:** Funksiyalar Must / Should / Could ga bo'lindi va build tartibi tuzildi: sayt asosi → xarita → admin → aksiyalar → bot (do'kon) → bot (xaridor) → to'lov → marshrut.
- **Nega:** MVP (Minimum Viable Product) eng kichik, lekin foydali va ko'rsatsa bo'ladigan versiya. Tartib **bog'liqlik** bo'yicha tuziladi: bot do'konlar admin orqali qo'shilmaguncha ishlamaydi, shuning uchun admin oldin. Eng xavfli va hech narsa bog'liq bo'lmagan qism (marshrut) oxirida, muddat yetmasa uni kesish oson.
- **Muqobil:** Eng qiziq yoki eng qiyin narsadan boshlash (masalan bot yoki marshrut). Bu buyurtmachi asosiy narsani (do'konni topish) eng muhim deb bilmaganda yoki texnik xavfni erta tekshirish kerak bo'lganda yaxshiroq.
- **Tekshiruv savoli:** Nega admin dashboard Telegram botdan oldin quriladi?
- **Holat:** needs review

## 2026-12-13 — Transkripsiya noaniqligi va ASSUMPTION
- **Faza / stage:** 1 (Brainstorm)
- **Qaror / vaziyat:** "to'lov moslashgan" iborasi ikki xil o'qilishi mumkin edi; dasturchi "onlayn to'lov + responsive" deb qaror qildi, PRD da ASSUMPTION deb belgilandi.
- **Nega:** Buyurtmachidan so'ray olmasak, qaror qilamiz, lekin uni yashirmaymiz: ASSUMPTION belgisi, OPEN_QUESTIONS dagi yozuv va decisions.md keyin uni tekshirish va kerak bo'lsa o'zgartirishga imkon beradi.
- **Muqobil:** Jimgina bitta talqinni tanlash. Bu tez, lekin buyurtmachi boshqa narsani nazarda tutgan bo'lsa, butun to'lov qismi behuda bo'lib chiqadi.
- **Tekshiruv savoli:** ASSUMPTION ni PRD ga yozishdan nima foyda?
- **Holat:** needs review

## 2026-12-13 — Telegram bot: long polling va webhook
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** RESEARCH.md da MVP bot uchun webhook rejimi tavsiya qilindi (yakuniy qaror Faza 3 da).
- **Nega:** Long polling da bot Telegramdan doim "yangi xabar bormi?" deb so'rab turadi, shuning uchun doim yoqilgan server kerak. Webhook da Telegram xabarni o'zi bizning HTTPS manzilimizga yuboradi; server faqat xabar kelganda ishlaydi. Vercel kabi serverless hosting doim yoqilib turmaydi, shuning uchun unga webhook mos.
- **Muqobil:** Long polling: lokal ishlab chiqishda va doim yoqilgan serverda (Railway, VPS) oddiyroq, ochiq URL va SSL kerak emas.
- **Tekshiruv savoli:** Nega Vercel da long polling bilan bot ishlatib bo'lmaydi?
- **Holat:** needs review

## 2026-12-13 — Trigram qidiruv (pg_trgm) va lotin/kirill
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** Lotin/kirill qidiruv uchun: do'kon nomini lotinga keltirib `search_text` ustunida saqlash + PostgreSQL `pg_trgm` bilan o'xshashlik qidiruvi tavsiya qilindi.
- **Nega:** Trigram = so'zning 3 harflik bo'laklari ("adidas" → "adi", "did", "ida", "das"). Ikki so'zning umumiy bo'laklari qancha ko'p bo'lsa, ular shuncha o'xshash. Shuning uchun "adidaz" ham "adidas" ni topadi. Kirillni avval lotinga o'girsak, "Адидас" ham shu yo'l bilan topiladi.
- **Muqobil:** Oddiy `ILIKE '%so'z%'`: xato yozishni kechirmaydi. Alohida qidiruv tizimi (Meilisearch, Elasticsearch): kuchliroq, lekin yana bitta server; 15 ta do'kon uchun ortiqcha.
- **Tekshiruv savoli:** Nega so'rovni ham, do'kon nomini ham bir xil alifboga (lotinga) o'girish kerak?
- **Holat:** needs review

## 2026-12-13 — Xarita marshruti: graf va Dijkstra
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** Marshrut (F15) uchun yo'laklarni graf (tugun + qirra) sifatida saqlab, Dijkstra algoritmi bilan eng qisqa yo'lni topish tavsiya qilindi.
- **Nega:** Savdo markazi yo'laklarini nuqtalar (kirish, burilish, do'kon eshigi, lift) va ularni bog'lovchi chiziqlar (masofa bilan) deb tasavvur qilsak, "do'kongacha yo'l" bu grafdagi eng qisqa yo'l masalasiga aylanadi. Dijkstra buni aniq hal qiladi; 30–60 tugun uchun brauzerda bir zumda ishlaydi.
- **Muqobil:** Tayyor SaaS (Mappedin): marshrut tayyor, lekin pullik va bizning nazoratimizda emas. Beacon bilan aniq joylashuv: uskunalar kerak, MVP ga ortiqcha.
- **Tekshiruv savoli:** Ikki qavat orasidagi marshrut grafda qanday ulanadi?
- **Holat:** needs review

## 2026-12-13 — Backend va frontend ni ajratish (Django API + Next.js)
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** Tavsiya: Django + DRF faqat ma'lumot (JSON API), admin va botni beradi; ommaviy sayt alohida Next.js (React) ilovasi bo'lib, API dan ma'lumot oladi. Bot Railway da doim yoqilgan serverda bo'lgani uchun long polling ham mumkin (oldingi "webhook" tavsiyasi Vercel uchun edi).
- **Nega:** Siz Django ni bilasiz, shuning uchun backend tez yoziladi va vaqtning asosiy qismi frontend ni o'rganishga ketadi. API orqali ajratilgan frontend ni keyin Telegram Mini App yoki mobil ilova ham qayta ishlatadi (TZ 2-bosqich).
- **Muqobil:** Django shablonlari (+ HTMX): bitta loyiha, bitta deploy, oddiyroq; lekin React va zamonaviy frontend o'rganilmaydi. Hammasi Next.js da (A variant): bitta til, lekin backend ham noldan.
- **Tekshiruv savoli:** Sayt va Telegram bot bitta bazadan foydalanishi uchun API qanday yordam beradi?
- **Holat:** needs review

## 2026-12-13 — AI natijasi = qoralama (human-in-the-loop)
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** AI yozgan kartochka matni yoki rasmdan olingan narx to'g'ridan-to'g'ri saytga chiqmaydi: u qoralama sifatida moderatsiya navbatiga tushadi (F9), admin tasdiqlaydi.
- **Nega:** Til modellari ishonchli ko'rinadigan, lekin noto'g'ri ma'lumot yozishi mumkin (masalan, mavjud bo'lmagan ish vaqti). Odam tekshiruvi xatoni ommaga chiqishdan oldin ushlaydi. AI yaratgan rasmni haqiqiy surat deb ko'rsatish xaridorni chalg'itadi, shuning uchun u faqat demo uchun.
- **Muqobil:** AI natijasini avtomatik chiqarish: tezroq, lekin xato va halollik xavfi; faqat past xavfli narsalar (masalan qidiruv sinonimlari) uchun mumkin.
- **Tekshiruv savoli:** Nega AI qidiruv sinonimlarini avtomatik qo'shish mumkin, lekin narxni emas?
- **Holat:** needs review

## 2026-12-13 — Telegram Mini App dizayn qoidalari
- **Faza / stage:** 1 (dizayn eskizlari)
- **Qaror / vaziyat:** Mockuplarda Telegramning yuqori paneli (Yopish / ⋯) va pastdagi katta asosiy tugma (MainButton / BottomButton) hisobga olindi; ranglar Telegram mavzusiga (yorug'/qorong'i) moslashishi kerak.
- **Nega:** Mini App Telegram ichida ochiladi: yuqori panel Telegramniki, asosiy harakat (Savatga qo'shish, To'lash) uchun Telegram o'zining pastki tugmasini beradi. Uni ishlatsak, ilova "native" his qilinadi. Manba: https://core.telegram.org/bots/webapps (2026-12-13 tekshirildi).
- **Muqobil:** Hammasini o'zimizning HTML tugmalar bilan qilish: oson, lekin Telegram ichida begona ko'rinadi.
- **Tekshiruv savoli:** Nega "To'lash" tugmasini sahifa ichida emas, Telegramning BottomButton orqali ko'rsatish yaxshiroq?
- **Holat:** needs review

## 2026-12-13 — Rang kontrasti (WCAG 4.5:1)
- **Faza / stage:** 1 (dizayn)
- **Qaror / vaziyat:** tcmall.uz ning mis rangi #BC7D6B oq fonda matn uchun ~3.2:1, bu yetarli emas. Matn va tugmalar uchun to'qroq #95594A ishlatildi, #BC7D6B faqat bezak (ikonka, chegara) uchun.
- **Nega:** Kichik matn kamida 4.5:1 kontrastga ega bo'lishi kerak (WCAG AA), aks holda ko'rish qiyin. PRD da accessibility talabi bor.
- **Muqobil:** Brend rangini aynan ishlatish: chiroyli, lekin quyosh ostida telefonda o'qib bo'lmaydi.
- **Tekshiruv savoli:** Qaysi holatda oq fonda #BC7D6B ishlatsa bo'ladi?
- **Holat:** needs review

## 2026-12-15 — Bepul hosting, uxlash va cold start
- **Faza / stage:** 2 (Research)
- **Qaror / vaziyat:** Dasturchi hosting faqat $0 bo'lsin dedi. Django uchun boshlang'ich nomzod Render Free: 15 daqiqa trafik bo'lmasa uxlaydi, ~1 daqiqada uyg'onadi. Bot qayerda ishlashi ochiq (OPEN_QUESTIONS #23).
- **Nega:** Bepul serverlar resursni tejash uchun ishlatilmayotgan dasturni to'xtatadi. Keyingi so'rov kelganda u qaytadan ishga tushadi, shu kutish "cold start" deyiladi. Serverless funksiya ham doimiy yoqilgan emas, lekin har so'rov uchun ishga tushishga moslangan.
- **Muqobil:** Pullik, doim yoqilgan server: cold start yo'q, lekin har oy to'lov. Haqiqiy buyurtmachi yoki tez javob shart bo'lganda yaxshiroq.
- **Tekshiruv savoli:** Nega long polling bilan ishlaydigan bot Render Free serverini uyg'oq ushlab tura olmaydi?
- **Holat:** needs review

## 2026-12-15 — Moderatsiya va audit jurnali farqi
- **Faza / stage:** 1 (qayta tekshiruv)
- **Qaror / vaziyat:** Ijarachi narxni admin tasdig'isiz o'zgartiradi, lekin har bir o'zgarish jurnalga yoziladi (kim, qachon, eski va yangi narx).
- **Nega:** Moderatsiya xatoni chiqishdan **oldin** to'xtatadi, lekin sekin. Audit jurnali to'xtatmaydi, lekin **keyin** kim nima qilganini topish va qaytarishga yordam beradi. Narx tez-tez o'zgaradi, shuning uchun tezlik muhimroq.
- **Muqobil:** Hamma narsani tasdiqlash (TZ talabi): xavfsizroq, lekin admin kechiksa saytda eski narx turadi.
- **Tekshiruv savoli:** Ijarachi adashib 500 000 o'rniga 50 000 so'm yozsa, audit jurnali nimaga yordam beradi va nimaga yordam bermaydi?
- **Holat:** needs review

## 2026-12-17 — .gitignore va .env: maxfiy ma'lumot qayerda turadi
- **Faza / stage:** 3 → 4 (Stage 1)
- **Qaror / vaziyat:** Neon ulanish manzili avval `.env.example` ga, keyin `.gitignore` ga yozildi. Ikkalasi ham git ga tushadi. Manzil `.env` ga ko'chirildi, `.env.example` da faqat bo'sh `DATABASE_URL=` qoldi.
- **Nega:** `.gitignore` git ga qaysi fayllarni kuzatmaslikni aytadi, lekin o'zi commit qilinadi. `.env` shu ro'yxatda bo'lgani uchun hech qachon push qilinmaydi. `.env.example` boshqalarga qaysi o'zgaruvchilar kerakligini ko'rsatadi, qiymatlarsiz.
- **Muqobil:** Kalitni to'g'ridan-to'g'ri kodga yozish: tez, lekin git tarixida abadiy qoladi va kalitni almashtirishga to'g'ri keladi.
- **Tekshiruv savoli:** Nega `.gitignore` maxfiy ma'lumot uchun xavfsiz joy emas, `.env` esa xavfsiz?
- **Holat:** understood (2026-12-17: "`.gitignore` ga `.env` yozilgani uchun u push qilinmaydi" — to'g'ri)

## 2026-12-17 — Sozlamalar muhit o'zgaruvchilaridan (12-factor config)
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `settings.py` `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` va `DATABASE_URL` ni `.env` dan o'qiydi (`python-dotenv` + `dj-database-url`). Qiymat bo'lmasa, Django tushunarli xato bilan to'xtaydi. `startproject` yaratgan `django-insecure-...` kaliti koddan olib tashlandi.
- **Nega:** Bitta kod lokal kompyuterda (`dev` baza, `DEBUG=True`) va Render da (`prod` baza, `DEBUG=False`) ishlaydi, faqat o'zgaruvchilar boshqacha bo'ladi. Kalit git ga tushmaydi. Xatoni erta va aniq ko'rsatish: "Set DATABASE_URL in .env" degan xabar sirli traceback dan yaxshiroq.
- **Muqobil:** `django-environ`: bitta kutubxona ikkala ishni qiladi, lekin u kattaroq va o'z sintaksisini o'rganish kerak. `dotenv` + `dj-database-url` kichik va Render qo'llanmalarida ham ishlatiladi.
- **Tekshiruv savoli:** Nega `DEBUG=True` production da xavfli?
- **Holat:** understood (2026-12-17: "xatolar boshqalarga ko'rinmaydi, faqat 500 chiqadi" — to'g'ri; qo'shimcha: kod, SQL va sozlamalar ko'rinishi)

## 2026-12-17 — Custom User modeli va rollar (Groups)
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `accounts.User(AbstractUser)` birinchi migratsiyadan oldin yaratildi. 4 ta rol (superadmin, content_manager, tenant, analyst) Django Groups bo'lib, data migratsiya (`0002_create_roles`) orqali yaratiladi.
- **Nega:** `AUTH_USER_MODEL` ni keyin almashtirish juda qiyin: admin, sessiya va ruxsat jadvallari user jadvaliga bog'lanib qoladi. Groups admin panelda boshqariladi va Django ruxsatlari (permissions) bilan birga ishlaydi. Data migratsiya rollarni har bir bazada (dev, test, prod) avtomatik yaratadi, qo'lda qo'shish esa unutiladi.
- **Muqobil:** User da `role` maydoni (choices): oddiyroq, lekin bitta foydalanuvchiga bitta rol beradi va Django ruxsatlari yonida ikkinchi tizim paydo bo'ladi.
- **Tekshiruv savoli:** Nega rollarni qo'lda admin panelda emas, migratsiya ichida yaratdik?
- **Holat:** understood (2026-12-17: "boshqa odam ishlatganda rollar yo'qolmaydi, ular kod bilan GitHub da saqlanadi" — to'g'ri)

## 2026-12-17 — Neon pooler va direct ulanish
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** Lokal ishda va testlarda `-pooler` siz (direct) manzil ishlatiladi.
- **Nega:** Pooler (PgBouncer) ko'p qisqa ulanishlarni bir nechta haqiqiy ulanishga yig'adi va ulanishlarni o'zida ochiq ushlab turadi. Django test oxirida `test_neondb` ni o'chirmoqchi bo'ladi, pooler esa unga hali ulangan bo'ladi va xato chiqadi. Direct ulanishda bunday muammo yo'q.
- **Muqobil:** Pooler: serverda bir vaqtda juda ko'p ulanish bo'lsa (serverless, ko'p worker) foydali. Unda server-side cursor larni o'chirish kerak (`DISABLE_SERVER_SIDE_CURSORS`).
- **Tekshiruv savoli:** Nega pooler orqali Django test bazasini o'chira olmadi?
- **Holat:** needs review

## 2026-12-17 — Qoidani qayerda tekshirish: validator va baza cheklovi (constraint)
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** Aksiya tugash vaqti boshlanishidan keyin bo'lishi va zona kodi bir qavatda takrorlanmasligi **baza darajasida** (`CheckConstraint`, `UniqueConstraint`) tekshiriladi. `svg_path` esa **validator** bilan tekshiriladi: faqat SVG buyruqlari va raqamlar.
- **Nega:** Validator faqat forma yoki `full_clean()` chaqirilganda ishlaydi. Skript yoki `objects.create()` uni chetlab o'tadi. Baza cheklovi esa har qanday yozuvni to'xtatadi. `svg_path` validatori XSS dan himoya qiladi: xaritaga `<script>` yozib bo'lmaydi.
- **Muqobil:** Hamma narsani faqat Python da tekshirish: xatolar chiroyliroq ko'rsatiladi, lekin chetlab o'tish oson. Ko'pincha ikkalasi birga ishlatiladi.
- **Tekshiruv savoli:** Nega "aksiya tugashi boshlanishidan keyin" qoidasini faqat admin formada emas, bazada ham tekshiramiz?
- **Holat:** needs review

## 2026-12-17 — QuerySet metodlari: `active()` va `visible()`
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `Promotion.objects.active()`, `Store.objects.visible()` va `Product.objects.visible()` qo'shildi. Aksiyada "faol" degan saqlangan belgi yo'q: vaqt har so'rovda tekshiriladi.
- **Nega:** "Nimani mehmonga ko'rsatish mumkin" qoidasi bitta joyda yoziladi. API, bot va sayt shu metodni chaqiradi, shuning uchun biror joyda yashirin do'kon tasodifan chiqib qolmaydi. Saqlangan "faol" belgisini kimdir o'z vaqtida o'chirishi kerak bo'lardi (cron); sana bo'yicha filtrda bunga ehtiyoj yo'q.
- **Muqobil:** Har bir view da `filter(is_hidden=False, ...)` ni qayta yozish: tez, lekin bitta joyda unutilsa, xato chiqadi.
- **Tekshiruv savoli:** Nega aksiyada `is_active` maydoni yo'q?
- **Holat:** understood (2026-12-17: "is_active bo'lsa, qo'lda o'chirish kerak, unutilsa aksiya turaveradi; usiz hammasi avtomatik" — to'g'ri)

## 2026-12-17 — Admin: inline, autocomplete va N+1 so'rov muammosi
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** Do'kon sahifasi ichida rasm, mahsulot va aksiyalar `inline` bo'lib tahrirlanadi. Do'kon tanlash `autocomplete` bilan ishlaydi. Ro'yxatlarda `select_related` / `prefetch_related` ishlatildi.
- **Nega:** Inline bilan ijarachi va menejer hamma narsani bitta sahifada ko'radi. Autocomplete do'kon ko'p bo'lganda ham tez ishlaydi. `select_related` siz 50 ta qatorli ro'yxat har qator uchun alohida SQL so'rov yuboradi (1 + 50 = "N+1" muammo). Neon uzoqda (Frankfurt), shuning uchun har ortiqcha so'rov sezilarli sekinlik beradi.
- **Muqobil:** Har bir model uchun alohida sahifa (oddiyroq, lekin ko'p bosish kerak); oddiy `select` ro'yxat (do'kon kam bo'lsa yetadi).
- **Tekshiruv savoli:** "N+1 so'rov" nima va `select_related` uni qanday hal qiladi?
- **Holat:** understood (2026-12-18: "so'rovlar soni muammosi, select_related bitta so'rov qiladi" — to'g'ri; qo'shimcha: 1 + har qator uchun 1, JOIN bilan bitta)

## 2026-12-18 — Transliteratsiya va trigram qidiruv (pg_trgm)
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** Do'kon nomi va kalit so'zlari saqlanganda `normalize()` orqali lotin, kichik harfli `search_text` ga aylanadi. Qidiruv so'zi ham shunday o'giriladi. Keyin ikki xil tekshiruv bor: so'z bo'lagi ("adi") yoki trigram o'xshashligi ≥ 0.4 ("adidaz").
- **Nega:** Trigram so'zni 3 harfli bo'laklarga ajratadi: "adidas" → "adi", "did", "ida", "das"... Ikki so'zning umumiy bo'laklari qancha ko'p bo'lsa, ular shuncha o'xshash. Shuning uchun bitta xato harf bir-ikkita bo'lakni buzadi, qolgani mos keladi. GIN indeks bu qidiruvni do'kon ko'p bo'lganda ham tez qiladi. Ikkala yozuvni (lotin va kirill) bitta lotin ko'rinishga keltirish qidiruvni oddiylashtiradi.
- **Muqobil:** Full-text search (uzun matnlar uchun yaxshi, lekin nomdagi xatoni kechirmaydi); Meilisearch kabi alohida qidiruv serveri (minglab yozuvda kuchli, bizga ortiqcha xizmat).
- **Tekshiruv savoli:** Nega "Адидас" va "adidaz" ikkalasi ham "Adidas" ni topadi, lekin "televizor" hech narsani topmaydi?
- **Holat:** needs review

## 2026-12-18 — Django REST Framework, /health va rate limit
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `djangorestframework` qo'shildi. `/health` oddiy Django view: bazaga murojaat qilmaydi, `{"status": "ok", "version": ...}` qaytaradi. API uchun `AnonRateThrottle` bor: bitta IP dan daqiqasiga 120 ta so'rov.
- **Nega:** DRF modelni JSON ga aylantirishni (serializer), sahifalash va throttling ni tayyor beradi. `/health` ni Render har bir necha daqiqada tekshiradi. Agar u bazaga so'rov yuborsa, Neon hech qachon "uxlamaydi" va bepul soatlar tugaydi. Rate limit esa bitta odam yoki skript serverni so'rovlar bilan to'ldirib yuborishiga yo'l qo'ymaydi.
- **Muqobil:** Oddiy `JsonResponse` view lar: API 2–3 ta endpointdan iborat bo'lsa yetadi, lekin bizda 7 ta endpoint, filtrlar va ichma-ich ma'lumot bor.
- **Tekshiruv savoli:** Nega `/health` bazaga so'rov yubormaydi va buning qanday kamchiligi bor?
- **Holat:** needs review

## 2026-12-18 — Serializer, Prefetch va assertNumQueries
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `mall/serializers.py` modelni JSON ga aylantiradi. `/api/v1/floors` qavat va zonalarni `prefetch_related(Prefetch("zones", ...select_related("store")))` bilan oladi. Test `assertNumQueries(2)` bilan so'rovlar soni oshmasligini tekshiradi.
- **Nega:** Serializer API "shartnomasi": qaysi maydonlar tashqariga chiqishini aniq aytadi (masalan `search_text` va `is_hidden` chiqmaydi). `select_related` bitta bog'liq obyektni (zona → do'kon) JOIN bilan oladi. `prefetch_related` esa ko'p bog'liq obyektlarni (qavat → zonalar) ikkinchi so'rov bilan oladi. `assertNumQueries` kelajakda kimdir N+1 ni qaytarib qo'ysa, testni qizil qiladi.
- **Muqobil:** `fields = "__all__"`: yozish tez, lekin yangi maydon (masalan maxfiy ma'lumot) avtomatik API ga chiqib ketadi.
- **Tekshiruv savoli:** `select_related` va `prefetch_related` farqi nima va qaysi biri "qavat → zonalar" uchun kerak?
- **Holat:** understood (2026-12-18: to'g'ri javob; aniqlik: prefetch ikkinchi alohida so'rov yuboradi)

## 2026-12-18 — Management command va idempotentlik
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `python manage.py seed_demo` buyrug'i yozildi (`mall/management/commands/`). U `update_or_create` ishlatadi, shuning uchun uni necha marta ishga tushirsangiz ham natija bir xil: 12 ta do'kon, dublikatlar yo'q. Hammasi bitta tranzaksiyada (`@transaction.atomic`) bajariladi.
- **Nega:** Bunday xususiyat **idempotentlik** deyiladi: bir amalni qayta bajarish natijani o'zgartirmaydi. Seed dev, test va prod bazada bir necha marta ishlatiladi; har safar dublikat qo'shsa, demo buziladi. Tranzaksiya o'rtada xato chiqsa yarim to'ldirilgan baza qolmasligini ta'minlaydi. Admin panelda o'zgartirilgan majmua ma'lumoti saqlanib qoladi (faqat yo'q bo'lsa yaratiladi).
- **Muqobil:** Django fixture (`loaddata demo.json`): oddiy, lekin sanalar qotib qoladi (aksiya "bugundan 14 kun" bo'lolmaydi) va bog'lanishlar (zona → do'kon) ni qo'lda id bilan yozish kerak.
- **Tekshiruv savoli:** Seed buyrug'i nega `create` emas, `update_or_create` ishlatadi?
- **Holat:** understood (2026-12-18: to'g'ri; qo'shimcha: mavjud yozuvning `defaults` maydonlari yangilanadi)

## 2026-12-18 — CI (Continuous Integration) va GitHub Actions
- **Faza / stage:** 4 (Stage 1)
- **Qaror / vaziyat:** `.github/workflows/tests.yml`: har push va pull request da GitHub o'z serverida Postgres 18 ni ishga tushiradi, kutubxonalarni o'rnatadi, migratsiya unutilmaganini tekshiradi va 54 ta testni ishlatadi.
- **Nega:** CI "mening kompyuterimda ishlayapti" muammosini yo'q qiladi: testlar toza muhitda, har safar avtomatik o'tadi. Qizil belgi = kod buzilgan, merge va deploy qilinmaydi. Vaqtinchalik baza (service container) maxfiy kalit talab qilmaydi va Neon ga tegmaydi.
- **Muqobil:** Testlarni faqat qo'lda ishga tushirish: unutiladi. Neon da alohida CI bazasi: haqiqiyroq, lekin GitHub ga maxfiy kalit berish va bepul soatlarni sarflash kerak.
- **Tekshiruv savoli:** Nega CI dagi `DJANGO_SECRET_KEY` ni ochiq yozish mumkin, lekin `.env` dagisini yo'q?
- **Holat:** understood (2026-12-18: to'g'ri — CI kaliti vaqtinchalik soxta muhit uchun, `.env` da haqiqiy ma'lumot)

## 2026-12-18 — Next.js: Server Components, `[locale]` papkasi va proxy
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Sahifalar `app/[locale]/` ichida. `[locale]` — dinamik qism: `/uz` da u "uz", `/ru` da "ru". `proxy.ts` "/" ni brauzer tiliga qarab `/uz` yoki `/ru` ga yo'naltiradi. Matnlar `messages/uz.json` va `ru.json` da, `getDictionary()` ularni serverda o'qiydi. `generateStaticParams` ikkala tildagi sahifani build paytida oldindan tayyorlaydi.
- **Nega:** Next.js da komponentlar odatda **Server Component**: ular serverda ishlaydi va brauzerga tayyor HTML ketadi, JavaScript emas. Shuning uchun tarjima fayllari brauzerga yuklanmaydi va sahifa tez ochiladi. Oldindan tayyorlangan (static) sahifa Render uxlab qolsa ham ochiladi — bu Stage 2 ning "tayyor" sharti.
- **Muqobil:** next-intl kutubxonasi (ko'p funksiya, lekin yana bitta bog'liqlik) yoki tilni cookie da saqlash (manzil bitta bo'ladi, Google ikki tilni alohida ko'rmaydi).
- **Tekshiruv savoli:** Server Component bilan Client Component ning farqi nima va nega tarjima matnlari serverda o'qiladi?
- **Holat:** needs review

## 2026-12-19 — `"use cache"`, `server-only` va maxfiy bo'lmagan env o'zgaruvchilar
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** `frontend/lib/api.ts` dagi har funksiya `"use cache"` bilan belgilangan: natija keshda saqlanadi, 1 soatdan keyin fonda yangilanadi, 30 kungacha o'chmaydi. Fayl boshida `import "server-only"`: uni brauzer kodiga qo'shib bo'lmaydi. API manzili `API_URL` (prefikssiz), `NEXT_PUBLIC_API_URL` emas.
- **Nega:** Kesh mehmonga darhol javob beradi, Render uxlasa ham. `NEXT_PUBLIC_` bilan boshlangan o'zgaruvchi brauzerga yuboriladi va hamma ko'radi; serverda qoladigan qiymatlar uchun prefiks qo'yilmaydi. `server-only` xato bilan "bu kod brauzerga tushib qolmasin" degan qoidani avtomatik tekshiradi.
- **Muqobil:** Brauzerdan to'g'ridan-to'g'ri Django ga so'rov (`useEffect` + `fetch`): oddiyroq ko'rinadi, lekin Render uxlasa sahifa bo'sh turadi, Google bo'sh sahifani ko'radi va CORS kerak bo'ladi.
- **Tekshiruv savoli:** Nega API manzili `NEXT_PUBLIC_API_URL` emas, `API_URL` deb nomlangan? Agar unga maxfiy kalit qo'shsak va `NEXT_PUBLIC_` qilsak nima bo'ladi?
- **Holat:** understood (2026-12-19: to'g'ri — `NEXT_PUBLIC_` brauzer kodiga tushadi, `API_URL` serverda qoladi)

## 2026-12-19 — Client Component faqat kerak joyda; GET forma JavaScript siz ishlaydi
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Bosh sahifa Server Component. Faqat ikkita kichik qism `"use client"`: `BottomNav` (hozirgi manzilni bilish kerak, `usePathname`) va `ActiveUntil` (brauzer soatiga qarab tugagan aksiyani yashiradi, `useSyncExternalStore`). Qidiruv oddiy `<form method="get">`: JavaScript yuklanmasa ham `/uz/stores?q=...` ga olib boradi.
- **Nega:** Client Component kodi brauzerga yuklanadi va telefonni sekinlashtiradi; shuning uchun faqat brauzer kerak bo'lgan joyda ishlatiladi. `useSyncExternalStore` serverda bitta qiymat (aksiya ko'rinadi), brauzerda boshqasini (vaqt o'tdimi?) beradi va React "hydration" xatosisiz almashtiradi. Oddiy HTML forma — "progressive enhancement": sekin internetda ham ishlaydi.
- **Muqobil:** Butun sahifani `"use client"` qilish (React da odatiy, lekin ko'p JavaScript, SEO yomonroq); qidiruvni `onSubmit` + `router.push` bilan qilish (JS yuklanmaguncha ishlamaydi).
- **Tekshiruv savoli:** Nega `BottomNav` Client Component, bosh sahifaning o'zi esa Server Component?
- **Holat:** understood (2026-12-19: to'g'ri; aniqlik: BottomNav brauzerdagi `usePathname` uchun client bo'lishi shart, shuning uchun client qismi kichik saqlanadi)

## 2026-12-19 — CORS (Cross-Origin Resource Sharing)
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Sayt (`localhost:3000`, keyin Vercel) va API (`127.0.0.1:8000`, keyin Render) — har xil "origin". Brauzer boshqa origin ga JavaScript so'rovini faqat server ruxsat bersa bajaradi. `django-cors-headers` faqat `/api/` uchun, faqat GET va faqat bizning sayt manziliga ruxsat beradi.
- **Nega:** Bu brauzerning himoyasi: begona sayt sizning brauzeringiz nomidan boshqa saytga so'rov yuborib, javobni o'qiy olmasligi uchun. Ruxsat ro'yxati qancha tor bo'lsa, shuncha xavfsiz. `CORS_ALLOW_ALL_ORIGINS = True` ishlaydi, lekin istalgan sayt API ni o'z sahifasidan chaqira oladi.
- **Muqobil:** Next.js orqali proxy (brauzer faqat o'z saytiga murojaat qiladi, CORS kerak emas). Lekin unda hamma mehmon Django ga Vercel ning bir nechta IP sidan keladi va rate limit hammaga bitta bo'lib qoladi.
- **Tekshiruv savoli:** `curl` bilan API ni istalgan joydan chaqirish mumkin. Unda CORS nimani himoya qiladi?
- **Holat:** understood (2026-12-19: to'g'ri — brauzerdagi foydalanuvchini himoya qiladi; aniqlik: serverni rate limit va login himoya qiladi, CORS emas)

## 2026-12-19 — Deploy asoslari: build va start, proxy ortidagi Django, HTTPS
- **Faza / stage:** 4 (Stage 2)
- **Qaror / vaziyat:** Render `render.yaml` dan sozlanadi (Infrastructure as Code). `build.sh` har deployda: kutubxonalar, `collectstatic`, `migrate`, `seed_demo --if-empty`. Start: `gunicorn config.wsgi`. Prod da: `DEBUG=False`, HTTPS ga majburiy yo'naltirish (`/health` dan tashqari), xavfsiz cookie lar, HSTS 1 soat, `NUM_PROXIES=1`.
- **Nega:** `runserver` faqat ishlab chiqish uchun; prod da gunicorn kabi WSGI server ishlaydi. Render HTTPS ni o'zi ochadi va Django ga oddiy HTTP yuboradi, asl sxemani `X-Forwarded-Proto` da aytadi — Django buni bilmasa, HTTPS sahifani HTTP deb o'ylab cheksiz redirect qiladi. Proxy ortida mehmon IP si `X-Forwarded-For` sarlavhasida keladi; nechta proxy borligini aytmasak, soxta sarlavha bilan rate limitni aylanib o'tish mumkin. Sozlamani faylda saqlash har qanday odamga deployni qayta takrorlash imkonini beradi.
- **Muqobil:** Render dashboard da qo'lda sozlash (tez, lekin takrorlab bo'lmaydi va git da tarixi yo'q); Docker (to'liq nazorat, lekin bepul tarifda sekinroq build va o'rganish ko'proq).
- **Tekshiruv savoli:** Nega `/health` HTTPS ga yo'naltirishdan istisno qilindi? Agar istisno bo'lmasa nima bo'lardi?
- **Holat:** needs review
