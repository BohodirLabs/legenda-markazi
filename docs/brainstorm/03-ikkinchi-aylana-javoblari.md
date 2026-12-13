# 03 — Brainstorm 2-aylana: marketplace bot, to'lov, marshrut, prioritet

- **Sana:** 2026-12-13 · **Faza:** 1 (Brainstorm)
- **Ishtirokchilar:** Anvar (dasturchi), AI (mentor)

## Tuzatish (1-aylana)
- **#2 aniqlashtirildi:** marketplace kerak, lekin **Telegram bot orqali**. Alohida mobil va web
  marketplace ilovasi keyinroq. (Bu `decisions.md` dagi "no marketplace" yozuvini almashtiradi.)
- **#3 qo'shildi:** onlayn to'lov ham, responsive ham kerak.

## Savollar va javoblar
| # | Savol | Anvar javobi | Izoh |
|---|---|---|---|
| 1 | To'lov nima uchun? | Mahsulot xarid qilish uchun | Bot ichidagi marketplace orqali |
| 2 | Bot orqali do'kon nima qila oladi, kim tasdiqlaydi? | Bot orqali savdo qila oladi, buning uchun admin dashboard ham kerak | Do'kon: mahsulot, narx, buyurtmalar. Admin: nazorat |
| 3 | Do'kon botga qanday kiradi? | Admin dashboard orqali | Admin do'konni qo'shadi va unga kirish beradi |
| 4 | Xaritada marshrut kerakmi? | Ha, yo'nalish marshruti ham kerak | Indoor navigatsiya: research da o'rganiladi |
| 5 | Prioritet | AI tavsiya qilsin | Pastda |

## AI talqini (ASSUMPTION)
- "Alohida mobil va web ilova keyinroq" deganda **marketplace** ning alohida ilovasi nazarda tutilgan,
  savdo markazining **ma'lumot sayti** (xarita, do'konlar, aksiyalar) esa v1 da bor.
- Xaridor botda: do'kon/mahsulotlarni ko'radi, buyurtma beradi, to'laydi, keyin do'kondan oladi.
  Yetkazib berish v1 da yo'q (olib ketish, "pickup").

## AI tavsiya qilgan ketma-ketlik
1. Sayt asosi: do'konlar katalogi, kategoriyalar, qidiruv, do'kon sahifasi (uz/ru, responsive, demo ma'lumot)
2. Interaktiv qavat xaritasi: do'konni qizil nuqta bilan ko'rsatish
3. Admin dashboard: do'konlar, kategoriyalar, aksiyalar, do'konga bot kirishini berish
4. Aksiyalar bo'limi va bosh sahifa (media, dron video joyi)
5. Telegram bot, do'kon tomoni: mahsulot qo'shish, narx o'zgartirish
6. Telegram bot, xaridor tomoni: katalog, savat, buyurtma
7. Onlayn to'lov (test rejimida)
8. Xaritada marshrut

Nega shunday: 1–4 bitta yaxlit, ko'rsatsa bo'ladigan sayt beradi (buyurtmachining birinchi xabari
asosan shu haqida). Bot do'konlar admin orqali qo'shilganidan keyingina ishlaydi, shuning uchun
admin undan oldin. To'lov uchun merchant shartnoma kerak, demo uchun test rejimi. Marshrut eng
murakkab va boshqa hech narsa unga bog'liq emas, shuning uchun oxirida; muddat yetmasa soddalashtiriladi.

## Xavf
- Hajm 1–2 haftaga katta. 5–8 bandlar muddatga sig'masa, ular soddalashtiriladi yoki keyingi versiyaga o'tadi.
