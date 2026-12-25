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
| 2026-12-18 | Claude Code / Claude Opus 5.5 | 4 | ~2.9 (00:00–01:05 va 22:10–24:00) | 330K + 15.90M / 109K | 7.99 | Qidiruv; o'qish API si, `/health`, `seed_demo`, GitHub Actions, **0.1.0 relizi**; Stage 2: Next.js skeleti. Kechki qism 2026-12-19 da qo'shildi |
| 2026-12-19 | Claude Code / Claude Opus 5.5 (+ Haiku 5.5) | 4 | ~4.7 (00:00–03:15 va 22:34–24:00) | 384K + 37.43M / 168K | 12.67 | Stage 2: API client, bosh sahifa, katalog (CORS), do'kon sahifasi, deploy fayllari, CI 3 marta tuzatildi, **Render API jonli**, rate limit o'lchovi; Neon qarori; **Vercel sayt jonli**, responsive (planshet, kompyuter). Kechki qism 2026-12-20 da qo'shildi |
| 2026-12-20 | Claude Code / Claude Opus 5.5 | 4 | ~7.6 (00:00–00:10, 01:30–04:37 va 19:27–24:00) | 413K + 38.26M / 177K | 14.49 | CORS, superadmin, rate limit (`NUM_PROXIES=3`), **0.2.0 relizi**; kechqurun Stage 3: xarita, zoom, qizil belgi, "Keldim", klaviatura, **0.3.0 relizi**; Stage 4: ijarachi faqat o'z do'koni. Qator 2026-12-21 da yangilandi (oldin 04:36 dagi hisob, $4.65 edi) |
| 2026-12-21 | Claude Code / Claude Opus 5.5 (+ Haiku 5.5) | 4 | ~3.8 (00:10–03:56) | 396K + 34.90M / 158K | 13.08 | Stage 4: audit, kontent-menejer yashirishi, login bloki (django-axes), **mustaqil xavfsizlik tekshiruvi** (alohida sessiya, 4 tuzatish), qo'lda deploy, aksiyalar sahifalari, saqlanganda kesh yangilanishi; jonli. 03:56 dagi hisob (`saqla` dan keyingi tokenlar kirmagan) |
| 2026-12-22 | Claude Code (bulut sessiyasi) / Claude Opus 5.6 | 4 | noma'lum | noma'lum | noma'lum | Rasm yuklash tekshiruvi (bulut sessiyasida); tokenlar bu kompyuterdan ko'rinmaydi |
| 2026-12-23 | Claude Code / Claude Opus 5.5 | 4 | ~1.5 (22:31–24:00) | 98K + 1.87M / 17K | 1.49 | GitHub dan pull (rebase), `keyingi`, jonli 9-tekshiruv, 10-tekshiruv tashxisi boshlandi |
| 2026-12-24 | Claude Code / Claude Opus 5.5 (+ Haiku 5.5, Opus 5.6 subagent) | 4 | ~2.6 (00:00–02:36) | 191K + 7.73M / 56K | 3.19 + Opus 5.6 narxi noma'lum | 10-tekshiruv: URL va sir xatolari topildi, jonli o'tdi; startup tekshiruvi; **0.4.0 relizi**, push, deploy; Stage 5 bot kutubxonasi tadqiqoti. Tokenlar 2026-12-25 da yangilandi (oldin 02:36 dagi hisob, $3.00 edi) |
| 2026-12-25 | Claude Code / Claude Opus 5.6 | 4 | ~0.1 (07:15 dan) | 32K + 0.08M / 1K | noma'lum | `saqla`, commit va push. 07:17 dagi hisob (keyingi tokenlar kirmagan); skriptda Opus 5.6 narxi yo'q |

**Jami:** ~33.8 soat · 3.37M + 160.45M / 961K token · $72.29 + Opus 5.6 narxi (API narxida, `scripts/token_usage.py` 2026-12-25 07:17; 2026-12-13 dagi 3 ta va 2026-12-22 dagi bulut sessiyalari kirmagan, ularning tokenlari noma'lum)
