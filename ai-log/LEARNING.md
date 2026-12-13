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
