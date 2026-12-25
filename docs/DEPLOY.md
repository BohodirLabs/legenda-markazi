# Deploy

> Boshqa odam shu fayl bo'yicha loyihani noldan ishga tushira olishi kerak.
> Holat: **sinov deploy (Stage 2) tayyorlanmoqda**, hali jonli emas. Render hujjatlari 2026-12-19 da tekshirildi.

- **Jonli havola:** — (deploydan keyin yoziladi)
- **API:** https://legenda-api.onrender.com (2026-12-19 dan)
- **Hosting:** Render Free (Django API) · Vercel Hobby (Next.js sayt) · Neon Free (PostgreSQL, `prod` branch). Narx: $0.
- **Environment o'zgaruvchilar:** `.env.example` va `frontend/.env.example` da. Haqiqiy qiymatlar faqat Render va Vercel sozlamalarida turadi, git ga yozilmaydi.

```text
Brauzer ──> Vercel (Next.js, kesh) ──API_URL──> Render (Django, gunicorn) ──> Neon prod
   └──────── xato harfli qidiruv (CORS) ────────────┘
```

## Bepul tarif cheklovlari (bilib turing)

| Xizmat | Cheklov | Bizga ta'siri |
|---|---|---|
| Render Free | 15 daqiqa so'rov bo'lmasa uxlaydi, ~1 daqiqada uyg'onadi; oyiga 750 soat; shell yo'q; pre-deploy buyrug'i yo'q; disk vaqtinchalik | Sayt keshdan ochiladi (ARCHITECTURE 5.1). Migratsiya `build.sh` da. Superadmin lokal kompyuterdan yaratiladi. Yuklangan rasmlar deploydan keyin yo'qoladi (Stage 4 da R2) |
| Vercel Hobby | Faqat shaxsiy, notijorat foydalanish | Portfolio demo uchun mos |
| Neon Free | Kompyut soatlari cheklangan, 5 daqiqada uxlaydi | `/health` bazaga tegmaydi |

Manbalar: [Render Free](https://render.com/docs/free), [Blueprint spec](https://render.com/docs/blueprint-spec), RESEARCH.md 3.2–3.5.

## Birinchi deploy (bir marta)

Tartib muhim: API birinchi, chunki sayt build paytida API dan ma'lumot oladi.

### 1. Neon: `prod` branch
1. [console.neon.tech](https://console.neon.tech) → loyiha → **Branches** → **Create branch**, nomi `prod`, manba `main`.
   (Demo ma'lumot ham ko'chadi; keyin `seed_demo --if-empty` uni qayta yozmaydi.)
2. `prod` → **Connect** → "Connection pooling" **o'chiq** (direct host, `-pooler` siz) → ulanish satrini nusxalang.
   Uni hech qayerga yozmang, faqat 2-qadamda Render ga qo'ying.

### 2. Render: API
1. [dashboard.render.com](https://dashboard.render.com) → **New** → **Blueprint** → GitHub dan `legenda-markazi` repo, branch `plot`.
2. Render `render.yaml` ni o'qiydi va ikki qiymatni so'raydi:
   - `DATABASE_URL` = 1-qadamdagi Neon `prod` satri
   - `DJANGO_CORS_ALLOWED_ORIGINS` = hozircha bo'sh qoldiring (3-qadamdan keyin to'ldiriladi)
3. **Apply**. Build: `pip install` → `collectstatic` → `migrate` → `seed_demo --if-empty`. 3–5 daqiqa.
4. Tekshiring: `https://<service>.onrender.com/health` → `{"status": "ok", "version": "<VERSION>"}`.

### 3. Vercel: sayt
1. [vercel.com/new](https://vercel.com/new) → GitHub dan `legenda-markazi` → **Root Directory: `frontend`** (Framework: Next.js, avtomatik).
2. **Environment Variables** (Production va Preview):
   - `API_URL` = `https://<service>.onrender.com`
   - `NEXT_PUBLIC_API_URL` = `https://<service>.onrender.com` (sir emas, brauzerga ochiq)
3. **Deploy**. Build API dan ma'lumot oladi; Render uxlab yotgan bo'lsa, birinchi so'rov ~1 daqiqa kutadi, bu normal.
4. Production branch: Vercel **Settings → Git → Production Branch** = `plot`.

### 4. Render: CORS ni yakunlash
Render → `legenda-api` → **Environment** → `DJANGO_CORS_ALLOWED_ORIGINS` = `https://<sayt>.vercel.app` → **Save, rebuild and deploy**.

### 4a. Kesh yangilanishi uchun umumiy sir (Stage 4)
Admin da saqlanganda Django saytga "shu sahifalarni yangila" deb xabar beradi (`POST /api/revalidate`). Ikkala tomonda **bir xil** sir bo'lishi kerak:
1. Sir yarating (kamida 32 belgi): `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Hech qayerga (chat, git) yozmang.
2. Vercel → loyiha → **Settings → Environment Variables** → `REVALIDATE_SECRET` = shu sir (Production). Keyin **Redeploy**.
3. Render → `legenda-api` → **Environment** → `REVALIDATE_SECRET` = shu sir → **Save, rebuild and deploy**. (`REVALIDATE_URL` `render.yaml` da yozilgan.)
4. Diqqat (2026-12-24 da ikkalasi ham bo'lgan): qiymatlarni **oddiy matn** sifatida joylang (qavs, qo'shtirnoq, bo'sh joysiz) va saqlangach qayta o'qing; Render logida `unknown url type` = URL buzuq, `HTTP Error 401` = sir mos emas yoki Vercel **Redeploy** qilinmagan. Sir faqat `legenda-mall` loyihasida bo'lishi kerak.
5. Sirni almashtirish: ikkala joyda yangi qiymat, ikkalasini qayta deploy. Sir mos kelmasa, sayt baribir 1 soatda o'zi yangilanadi (Render logida "Site cache refresh failed").

### 4b. Telegram botni ulash (Stage 5)
Serverga bot tokeni kerak emas, faqat webhook siri kerak (decisions.md 2026-12-25). Avval **sinov boti** bilan qiling.
1. Yangi sir yarating (4a dagi buyruq bilan, lekin boshqa qiymat; faqat harf, raqam, `_` va `-`). Chatga va git ga yozmang.
2. Render → `legenda-api` → **Environment** → `TELEGRAM_WEBHOOK_SECRET` = shu sir → **Save, rebuild and deploy**.
3. Telegram ga manzilni ayting. O'z kompyuteringizda (`<TOKEN>` BotFather dan):
   ```bash
   curl "https://api.telegram.org/bot<TOKEN>/setWebhook" -d url=https://legenda-api.onrender.com/telegram/webhook -d secret_token=<SIR> -d 'allowed_updates=["message"]'
   ```
   Windows PowerShell da `curl` boshqa buyruq, shuning uchun qatorlarni **bittadan** kiriting (token va sir buyruqlar tarixida qolmaydi):
   ```powershell
   $t = (Read-Host "Token").Trim()
   $s = (Read-Host "Sir").Trim()
   $b = @{ url = "https://legenda-api.onrender.com/telegram/webhook"; secret_token = $s; allowed_updates = @("message") } | ConvertTo-Json
   Invoke-RestMethod "https://api.telegram.org/bot$t/setWebhook" -Method Post -ContentType "application/json" -Body $b
   Invoke-RestMethod "https://api.telegram.org/bot$t/getWebhookInfo" | Select-Object -ExpandProperty result
   Remove-Variable t, s, b
   ```
   Kutilgan: `"ok":true`. Token — botning kaliti: skrinshotga ham tushmasin. Oshkor bo'lsa, BotFather → `/revoke`.
4. Botga `/start` yozing. Javob bo'lmasa: `https://api.telegram.org/bot<TOKEN>/getWebhookInfo` dagi `last_error_message` ni o'qing. `403` = sirlar har xil, `404` = Render da sir yo'q yoki 32 belgidan qisqa.
5. O'chirish: `.../deleteWebhook`, yoki Render dan sirni olib tashlash.

### 5. Superadmin (Render da shell yo'q)
Lokal kompyuterda, `backend/` papkasida, faqat shu buyruq uchun prod bazaga ulanib:

```bash
# PowerShell
$env:DATABASE_URL = "<Neon prod satri>"; .venv/Scripts/python manage.py createsuperuser; Remove-Item Env:DATABASE_URL
```
`.env` faylini o'zgartirmang: u `dev` bazaga qarab turishi kerak.

### 6. Bloklangan loginni ochish (django-axes)
Bir xil login va IP dan 5 marta noto'g'ri parol kiritilsa, shu juftlik 15 daqiqa bloklanadi, keyin o'zi ochiladi.
Kutib bo'lmasa: superadmin `/admin/axes/accessattempt/` sahifasida shu qatorni o'chiradi. Yoki lokal kompyuterdan, 5-banddagi kabi prod bazaga ulanib:

```bash
.venv/Scripts/python manage.py axes_reset_username <login>
```

## Har deploydan keyingi tekshiruv

| # | Tekshiruv | Kutilgan natija |
|---|---|---|
| 1 | `curl https://<api>/health` | 200, `version` = `VERSION` fayli |
| 2 | `curl -I http://<api>/api/v1/stores` | 301 → `https://` |
| 3 | `https://<api>/admin/` | Login sahifasi CSS bilan (WhiteNoise ishlayapti) |
| 4 | Sayt: `/uz`, `/ru`, `/uz/stores`, `/uz/stores/passo` | Ochiladi, ma'lumot bor |
| 5 | Sayt katalogida `pasoo` | "Balki shuni qidirgandirsiz: PASSO" (CORS ishlayapti) |
| 6 | Rate limit soxta IP bilan aylanib o'tilmaydi (pastda) | 120 dan keyin 429 |
| 7 | API parol qabul qilmaydi: `curl -H "Authorization: Basic Ym9zczp3cm9uZw==" https://<api>/api/v1/categories` | 200 (401/403 emas) |
| 8 | Login bloki: mavjud bo'lmagan login (`deploy-check`) bilan admin ga 5 marta noto'g'ri parol | 5-urinishda 429; 15 daqiqada o'zi ochiladi |
| 9 | `curl -X POST -d '{"tags":["stores"]}' https://<sayt>/api/revalidate` (sirsiz) | 401 |
| 10 | Admin da biror mahsulot narxini o'zgartiring, do'kon sahifasini 2–3 marta yangilang | Yangi narx bir necha soniyada chiqadi; Render logida "Site cache refresh failed" yo'q |

**6-tekshiruv** (Render haqiqiy IP ni qaysi sarlavhada berishini hujjatda yozmagan, shuning uchun o'zimiz tekshiramiz):

```bash
for i in $(seq 1 125); do curl -s -o /dev/null -w "%{http_code} " -H "X-Forwarded-For: 10.0.0.$i" https://<api>/api/v1/categories; done
```
Oxirida `429` chiqishi kerak. Ketma-ket so'rovlar 60 soniyadan uzoq cho'zilsa limit oynasi yangilanadi, shuning uchun parallel yuboring:

```bash
seq 1 200 | xargs -P 15 -I{} sh -c 'curl -s -o /dev/null -w "%{http_code}\n" -H "X-Forwarded-For: 10.9.0.$(({}%250))" https://<api>/api/v1/categories' | sort | uniq -c
```
Kutilgan: ~120 ta `200`, qolgani `429`. Hammasi `200` bo'lsa: `DJANGO_NUM_PROXIES` (Render da `3`: mijoz, Cloudflare, load balancer) yoki gunicorn worker soni noto'g'ri (decisions.md, 2026-12-20). 2026-12-20 natijasi: 120 × `200`, qolgani `429`.

## Yangi versiya chiqarish

1. `main` ga emas, `plot` ga push. GitHub Actions o'tishi shart: Render `autoDeployTrigger: checksPass` bilan faqat yashil commit ni deploy qiladi.
   CI yashil bo'lgach, deploy haqiqatan boshlanganini tekshiring: `gh api repos/BohodirLabs/legenda-markazi/deployments --jq '.[0].sha'` push qilingan commit bo'lishi kerak. 2026-12-21 da Render push ni (oxirgi commit faqat hujjat edi) jimgina o'tkazib yubordi, Events da yozuv ham yo'q edi: unda Render → Manual Deploy → **Deploy latest commit** ("Deploy a specific commit" emas: u avtomatik deployni o'chiradi).
2. Vercel har push da o'zi build qiladi.
3. Yuqoridagi tekshiruvlar.

## Rollback (orqaga qaytish)

Biror narsa buzilsa, **avval eski versiyani qaytaring, keyin sababini qidiring.**

| Qism | Qanday qaytariladi | Vaqt |
|---|---|---|
| Sayt (Vercel) | **Deployments** → oxirgi ishlagan deploy → ⋯ → **Instant Rollback** (Hobby tarifda faqat oldingi production deployga; undan eskisi uchun `git revert`) | Soniyalar |
| API (Render) | `legenda-api` → **Events** → oxirgi ishlagan deploy → **Rollback** | 1–3 daqiqa |
| Kod (git) | `git revert <commit>` → push. Teglar: `git checkout v0.1.0` bilan eski holatni ko'rish mumkin | CI + deploy |
| Baza (Neon) | **Branches** → `prod` → **Restore** (vaqt nuqtasiga qaytarish; bepul tarifdagi oyna uzunligi tekshirilmagan, Neon sahifasida ko'ring) | Daqiqalar |

**Migratsiya ehtiyoti:** Render rollback kodni qaytaradi, bazani emas. Yangi versiya ustun o'chirgan bo'lsa, eski kod ishlamasligi mumkin. Shuning uchun: ustunni o'chirish ikki relizda qilinadi (avval kod ishlatmay qo'yadi, keyingi relizda migratsiya o'chiradi).

## Zaxira nusxa (backup) rejasi

Demo uchun: Neon ning o'z tarixi (restore oynasi). Haqiqiy loyiha uchun reja (PRD: kunlik backup): kuniga bir marta `pg_dump` ni GitHub Actions cron bilan R2 ga yozish. Hozircha qilinmagan (OPEN_QUESTIONS #19).
