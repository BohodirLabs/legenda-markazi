# Xarajatlar (Costs)

> Har sessiya oxirida AI bitta qator qo'shadi. Oxirida loyiha qancha vaqt va pulga tushganini bilasiz:
> buyurtmachi ham, ish beruvchi ham aynan shuni so'raydi.
> Tokenlar va narx vositadan olinadi (Claude Code: `/cost` yoki `/usage`, Codex: `/status`, Gemini CLI: `/stats`).
> Noma'lum bo'lsa `unknown` yoziladi, hech qachon o'ylab topilmaydi.
>
> Claude Code uchun: `python3 scripts/token_usage.py` (lokal loglardan kunlik hisob, shu papkadagi hamma suhbatlar bilan).
> Tokenlar: yangi kirish (kesh yozish bilan) + keshdan o'qilgan / chiqish. K = ming, M = million.
> Narx: shu tokenlar API da qancha turishi (rasmiy narx, 2026-12-17). Obunada bu qo'shimcha to'lov emas.

| Sana | Vosita / model | Faza | Vaqt (soat) | Tokenlar (in / out) | Narx ($) | Izoh |
|---|---|---|---|---|---|---|
| 2026-12-13 | Claude Code (cloud) / Claude Opus 5.5 | 1 | 0.6 | unknown | unknown | Brainstorm 1–2, TZ tahlili, PRD v0.2. Tokenlar bulut sessiyasida ko'rinmadi |
| 2026-12-13 | Claude Code (cloud) / Claude Opus 5.5 | 1 | ~0.3 (07:58–08:17 UTC) | unknown | unknown | Telegram Mini App mockups, 3 yo'nalish |
| 2026-12-13 | Claude Code (cloud) / unknown | 2 | ~0.2 (08:05–08:16 UTC) | unknown | unknown | Research birinchi versiyasi; qator 2026-12-15 da jurnal vaqtidan qo'shildi |
| 2026-12-14 | Claude Code / Claude Opus 5.5 | 2 | ~0.1 (23:29–23:35) | 28K + 243K / 2K | 0.31 | Faqat `holat`; qator 2026-12-15 da qo'shildi |
| 2026-12-15 | Claude Code / Claude Opus 5.5 (+ Haiku 5.5) | 1–3 | ~2.6 (21:24–00:00) | 651K + 7.12M / 115K | 5.79 | Bepul hosting tadqiqoti, Legenda Mall nomi, Faza 1 qayta tekshiruvi, PRD v0.3, Faza 2 yopildi |
| 2026-12-16 | Claude Code / Claude Opus 5.5 | 3 | ~0.4 (00:00–00:21) | 131K + 2.39M / 16K | 1.85 | `saqla`, commit va push, `baho`; 01:54 va 20:55 dagi qisqa suhbatlar vaqti hisobga kirmagan. Qator 2026-12-17 da qo'shildi |
| 2026-12-17 | Claude Code / Claude Opus 5.5 | 3–4 | ~6.3 (00:34–03:34 va 20:40–24:00) | 709K + 14.53M / 142K | 11.42 | Faza 3 yopildi; Stage 1: Django loyihasi, Neon ulanish, User va 4 rol, do'kon modellari, admin panel. Kechki qism kun oxirida qo'shildi |
| 2026-12-18 | Claude Code / Claude Opus 5.5 | 4 | ~1.1 (00:00–01:05) | 18K + 1.77M / 15K | 0.81 | Transliteratsiya va qidiruv, `saqla`. 01:05 dagi hisob |

**Jami:** ~11.6 soat · 1.54M + 26.05M / 291K token · $20.18 (API narxida; 2026-12-13 dagi 3 ta bulut sessiyasi kirmagan, ularning tokenlari noma'lum)
