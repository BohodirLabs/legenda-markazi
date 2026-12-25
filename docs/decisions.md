# Decisions

Every decision someone could question later: a library, database, architecture,
hosting, data format, or an approach tried and rejected. Newest first.
Never edit an old entry: add a new one that supersedes it and say so.

<!--
## YYYY-MM-DD — <the decision, one line>
Why: <the reason, with the number or evidence that settled it>
Rejected: <alternatives and why not>
Revisit when: <the condition that would change it>
-->

## 2026-12-25 — Bot webhook: 30 messages a minute per chat, saved replies kept 2 days and sent only to their own chat
Why: the independent security review (session log 2026-12-25, 22:25) found that one person could flood the bot and the database, that `ProcessedUpdate` grew forever with Telegram ids in it, and that a repeated `update_id` (another bot on the same database, or the random id Telegram picks after a quiet week) sent an old reply to its old chat. The limit is per chat, because every update comes from Telegram's own servers; a dropped message gets 200, since any other status makes Telegram repeat it. The cleanup starts from a message, at most once an hour: Render Free has no scheduled jobs. 30 a minute and 2 days are our own choice (ASSUMPTION), not measured.
Rejected: a limit by IP (would block everyone at once); counting in the database (a flood would still write a row per message); a "too many messages" answer (more work for the flooder's benefit).
Revisit when: more than one gunicorn worker runs (the counter is in one process's memory), or real people reach the limit.

## 2026-12-25 — Bot search: any typed text is a store search; taps carry a mark (📂 category, 🏬 store) instead of saved state
Why: people type a name at any moment, so there is no "search mode" to enter or to remember, and nothing is lost when Render sleeps. The bot calls the same `search_stores` as the site's API (Latin, Cyrillic, one typo), `Store.objects.visible()` and `Promotion.objects.active()`, so both show the same data (Stage 5 definition of done). One result opens the card at once; up to 10 become buttons. The card has place, hours, contacts and running promotions; prices and photos stay on the store page, one tap away. 9 tests; three visibility rules broken on purpose, each caught.
Rejected: inline buttons with ids (two Telegram calls per tap, see the next entry); prices in the card (a long message; the site already shows them).
Revisit when: two stores have the same name (a tap opens the older one), or a category has more stores than fit a phone keyboard comfortably (about 20).

## 2026-12-25 — The bot answers inside the webhook response and saves that answer with the update id
Why: Telegram runs one Bot API method returned as the webhook's own answer (Bots FAQ, RESEARCH.md 3.6), and every menu step needs exactly one message. So the server holds no bot token, and there is no slow outside call inside the database transaction (the risk noted in the 2026-12-22 webhook entry). The weak spot is a lost answer while Render wakes up: Telegram repeats the update, and the saved `ProcessedUpdate.reply` is sent again without running the work twice. The menu uses ordinary keyboard buttons, whose taps are plain messages; inline buttons would need a second call (`answerCallbackQuery`) each time. `BotUser` keeps only the Telegram id and the language. 9 new tests; three rules broken on purpose, each caught.
Rejected: a separate `sendMessage` call per update (needs the token on the server and adds up to seconds inside the transaction); inline buttons for the menu (two calls per tap).
Revisit when: one update needs two or more messages, photos are sent, or the bot must write first (for example news of a promotion): then the token and outgoing calls are needed.

## 2026-12-25 — Bot library: none, plain Telegram Bot API (developer's choice)
Why: RESEARCH.md 3.6 compared three ways. Our Django runs sync under gunicorn (WSGI); aiogram and python-telegram-bot are async and need an event loop per request or a move to ASGI. The bot is simple (language, menu, search, store card, promotions), so plain JSON in and out of a Django view is enough, adds no dependency, and is tested with the normal test client. Supersedes "aiogram 3" in ARCHITECTURE.md.
Rejected: aiogram 3 (three new packages and our own integration for features we do not use yet); python-telegram-bot (its Django example needs ASGI + uvicorn, a different deploy).
Revisit when: tenants edit prices in the bot step by step (PRD F8a): then aiogram's ready-made dialog states are worth their cost.

## 2026-12-24 — Release 0.4.0 without R2 image storage; R2 moves to its own task
Why: the Stage 4 goal ("a tenant's new price shows within seconds") passed live check 10 on 2026-12-24 (new price on the site about 5 s after the save), and none of it depends on where images are stored. R2 waits for OPEN_QUESTIONS #31 (does enabling R2 need a card), which only the developer can check by hand; holding the release would block Stage 5 for an unknown time. Known limit, written in the CHANGELOG and TODOS: uploaded images are lost on every Render deploy until R2 is in.
Rejected: holding 0.4.0 until #31 is answered (blocks everything else for a setting that only touches images); a different store for images now (storing images in Neon would eat its 1 GB free limit, RESEARCH.md; Supabase storage would add a second provider for one feature).
Revisit when: #31 is answered; then R2 ships as 0.4.x (patch) or with the next stage.

## 2026-12-24 — The API checks REVALIDATE_URL and REVALIDATE_SECRET once at startup and logs what is wrong
Why: on 2026-12-24 a wrong value broke the cache refresh twice live (a URL pasted as a Markdown link, then a secret that did not match), and each time the only sign was a price that stayed old for up to an hour. `config_problems()` (`mall/revalidate.py`) names: one value set without the other, a URL that is not plain `https://` (localhost may use http), spaces or a line break at an end, a secret under 32 characters (the site refuses those). It never logs the secret. 5 tests; removing the URL rule makes 3 of them fail.
Rejected: refusing to start the server (a typo in an optional feature would take the whole public API down); checking only at the first save (the first sign would still come from a tenant); stripping spaces silently (hides a bad paste instead of teaching to fix it). A matching secret cannot be checked from Django; the 401 in the log covers that.
Revisit when: more settings call outside services (then one shared startup check).

## 2026-12-22 — Bot webhook: plain Django view, secret header, one ProcessedUpdate row in the same transaction as the handler
Why: Telegram repeats an update when it gets no 200 in time, which will happen while Render wakes up. `update_id` is the primary key of `ProcessedUpdate`, so the second copy is skipped; the row and the handler's database work share one transaction, so a failed handler leaves no row and the retry runs (7 tests; four rules broken on purpose, each caught). The sender is proved by `X-Telegram-Bot-Api-Secret-Token`, compared in constant time; without a secret of 32+ characters the address answers 404.
Not rate limited on purpose (AGENTS.md section 7 exception, same reason as /api/revalidate): a request without the secret is refused before the body is parsed or the database is touched, and all real updates come from Telegram's few addresses, so a limit per IP would block real users.
Rejected: remembering update ids in memory (lost when Render sleeps, not shared by gunicorn workers); saving the row before the handler in its own transaction (a crash would lose the message for good).
Revisit when: the handler starts calling Telegram inside the transaction (a crash after sending can repeat a message, and a slow call holds a connection), or old ProcessedUpdate rows need cleaning.

## 2026-12-22 — Image uploads: JPG, PNG or WebP by content, at most 5 MB, checked by one validator on all 5 image fields
Why: Django's ImageField accepts every format Pillow can read (GIF, TIFF, BMP...) and has no size limit, and tenants upload from their own phones. `validate_image_upload` (`mall/validators.py`) reads the real format from the file's content, because the name and Content-Type are chosen by the sender; the extension must match, so a PNG named `.html` is refused. Only new uploads are checked: Render Free loses uploaded files on deploy, and re-reading a lost file would turn a tenant's price change into a 500. 9 tests; each of the five rules broken on purpose makes at least one test fail. 5 MB and the three formats are an ASSUMPTION (OPEN_QUESTIONS #35).
Rejected: checking only the extension or Content-Type (both can be faked); a check in each admin form (five places to forget; a test now fails if a new image field has no validator); converting and shrinking every upload on the server (more CPU and memory than this task needs on Render Free).
Revisit when: #35 is answered, storage moves to R2 (#31), or iPhone users often get refused with HEIC files.

## 2026-12-21 — Cache refresh on save: Django signals → one POST /api/revalidate per save after commit, revalidateTag(tag, "max"), shared bearer secret
Why: the Stage 4 goal is "a tenant's new price shows within seconds". post_save/post_delete on the 8 mall models map to the cache tags of the pages that show them (`mall/revalidate.py`; store pages also carry "stores", so a category rename reaches all of them). Tags of one admin save (store + inlines) are collected and sent once in `transaction.on_commit`, so the site never re-fetches uncommitted data (a mutation that sends at once fails 2 of 8 tests). `"max"` (stale-while-revalidate) was chosen over `{ expire: 0 }`: the next visitor still gets the old copy instantly and the change appears on the following request (measured locally: 3rd visit, ~2 s), and if Render is asleep or fails the old page stays instead of a blocking wait or an error. The call has a 3 s timeout and never fails the save; the 1-hour refresh stays as the fallback. The secret is compared by hashing both sides and `timingSafeEqual`; under 32 characters the webhook is off.
Rejected: `{ expire: 0 }` (a visitor waits for Render's cold start, ~50 s, or gets an error); one webhook call per saved row (a store save with 10 products = 11 calls); a Celery/queue worker (Render Free has no background worker); refreshing everything on every save (wastes Neon compute hours).
Not rate limited on purpose (AGENTS.md section 7 exception): the endpoint does nothing without a 256-bit secret, which cannot be guessed by trying, and Vercel functions share no memory for a counter. Revisit if the endpoint ever does more than mark cache tags stale.
Revisit when: the Telegram bot (Stage 5) saves content (it goes through the same models, so the signals already cover it — check), or saves become slow because Vercel answers slowly.

## 2026-12-21 — Promotion page reads the cached promotions list; no detail endpoint; ended promotions answer 404
Why: `GET /api/v1/promotions` already returns every running promotion with all fields (3 in the demo; a mall has tens, not thousands), and it is cached with the `promotions` tag, so `/promotions/<id>` needs no new backend code and opens while Render sleeps. The id from the URL is checked strictly (`lib/promotions.ts`, 4 tests). An ended promotion is not in the list, so its page is a 404 with its own "Aksiya topilmadi" text and a link to all promotions; if it ends while the page is open, `ActiveUntil` shows "Bu aksiya tugadi" (ASSUMPTION, OPEN_QUESTIONS #34).
Rejected: `GET /api/v1/promotions/<id>` (more backend code and a second cache entry for the same data; needed only if ended promotions must stay viewable); a slug in the URL (titles change and repeat between stores, the id does not).
Revisit when: the customer answers #34 with "show ended promotions", or there are hundreds of running promotions.

## 2026-12-21 — Independent security review of Stage 4 (tenant scoping, audit, moderation, login lockout): 4 fixed, 1 accepted
Why: AGENTS.md section 7 asks for a review in a fresh session before shipping auth code. A separate Claude Code session read `git diff origin/plot..plot -- backend/` with five questions and no conclusions from this session (summary in ai-log/sessions/2026-12-21.md, 01:52). No high-severity finding. Fixed, each with a test that fails without the fix: (1) mall info, floors, zones, categories and users were changed in the admin without an audit row — now logged, users included (password changes use their own page and never reach the log); (2) DRF's default Basic auth made the public read API a second place to guess passwords — the API now has no authentication classes; (3) the "store" sidebar filter showed tenants the names of all stores, hidden ones too — removed for tenants; (4) Hide/Show actions now run in one transaction, so rows and audit rows are saved together or not at all.
Rejected: none of the fixes; accepted for now: password spraying from many IPs against one account is not stopped by the username + IP lockout (see the lockout entry below: revisit with a per-username limit or 2FA).
Revisit when: the Telegram bot (Stage 5) adds a second way to change content: it must write audit rows too, and gets its own review.

## 2026-12-21 — Login lockout: django-axes, 5 wrong passwords per username + IP pair, 15-minute cool-off
Why: AGENTS.md section 7 requires a rate limit on every login. Tenants log in from the mall's shared Wi-Fi (one public IP), so locking by IP alone would let one person's typos lock out everyone; locking by username alone would let anyone lock a tenant out on purpose. The pair blocks password guessing against one account; 15 minutes makes it end by itself without a support call. Behind Render, REMOTE_ADDR is the load balancer, so `config/client_ip.py` takes the client from X-Forwarded-For with the same NUM_PROXIES rule as the API rate limit (ignoring the header when NUM_PROXIES is unset). Attempts are stored in the database (axes default), because gunicorn workers do not share an in-memory cache. 10 tests, including a faked X-Forwarded-For.
Rejected: IP only (shared Wi-Fi); username only (lockout as a weapon); DRF throttling (the admin login is a Django view, not DRF); django-ipware (one more dependency for what 10 lines do with our measured proxy count); a permanent lock until an admin unlocks it (more support work for a small mall).
Revisit when: attempts come from many IPs against one account (password spraying): then add a second, higher per-username limit or 2FA for admins.

## 2026-12-21 — Content manager: all mall content, the audit log, no deletes but photos; hiding by Hide/Show actions
Why: the TZ roles say the content manager edits and hides any store's content; hiding (`is_hidden`) instead of deleting keeps the history the audit log points to. Migration 0005 grants view/add/change on the 8 mall models + view_auditlog; users and roles stay with the superadmin. "Hide selected" / "Show selected" actions write an audit row each and are removed for tenants (6 tests; with the tenant guard removed, the tenant test fails).
Rejected: delete permission for content managers (history lost, the same ASSUMPTION as OPEN_QUESTIONS #33); editing `is_hidden` only inside each form (slow for many rows, and an action is easier to audit).
Revisit when: the customer answers #33, or a real need to delete appears (for example, a store leaves the mall for good).

## 2026-12-21 — Audit log: one row per changed field, written by the admin (not by model signals)
Why: ARCHITECTURE.md asks for "who, when, object, field, old, new"; a row per field makes "all price changes of one store" a plain filter. Admin hooks (`save_model`, `save_formset`, `delete_model`) know the user and the form's old values without extra machinery; signals would need the current user from a thread-local. Names are copied into the row (username, object, related values by name), so history survives deletes. The log is read-only for everyone, superuser included (9 tests).
Rejected: django-simple-history (a full copy table per model: more than "old and new value", and its own admin); model signals with a thread-local user (hidden global state, harder to test).
Revisit when: changes start coming from outside the admin (the Stage 5 bot calls `audit.recorder.record` itself), or the log grows past what Neon free (0.5 GB) holds comfortably.

## 2026-12-20 — Tenant access: model permissions plus row scoping in the admin; no deletes except photos
Why: two layers, each tested: the `tenant` group gets only view/change on Store and view/add/change on Product, Promotion and StorePhoto (+ delete photo), migration 0004; `TenantScopedMixin` filters every admin query to `user.store`, so another store's id in the URL "does not exist". 13 tests; with the filter switched off, 10 of them fail. `is_hidden` and the store slug are read-only for tenants (moderation and shared links stay with staff).
Rejected: a separate tenant cabinet with its own views (more code to secure, ARCHITECTURE.md chose the admin); django-guardian object permissions (a row per object, overkill for "one tenant, one store"); letting tenants delete products (ASSUMPTION, OPEN_QUESTIONS #33: hiding keeps history for the audit log).
Revisit when: one tenant runs several stores, or the customer wants tenants to delete products.

## 2026-12-20 — Map zoom: react-zoom-pan-pinch 4.4.0, mouse wheel zooms only with Ctrl
Why: pinch, drag, double-tap and zoom-to-element come ready (ARCHITECTURE.md picked it); version pinned exactly, MIT, peer React "*", released 2026-11-19 (over 2 weeks old). A plain wheel over the map would trap page scrolling on desktop, so the wheel zooms only with Ctrl/Cmd (trackpad pinch sends Ctrl + wheel); +/- buttons are always there. `releaseAtBounds` gives a one-finger drag back to the page when the map is not zoomed.
Rejected: svg-pan-zoom (not React, we would sync its state by hand); our own pinch code (touch gestures are easy to get wrong on phones); wheel zoom without a key (page scroll gets stuck on the map).
Revisit when: users on the real phone test say the gestures feel wrong, or the library stops being maintained.

## 2026-12-20 — `NUM_PROXIES=3` on Render (supersedes 2026-12-19 "NUM_PROXIES=1")
Why: measured with the temporary `/debug/client-ip` (15 requests): X-Forwarded-For arrives as "client, Cloudflare edge (172.68/69/71.x), Render load balancer (10.29.x)". With 1 the limit counted the load balancer: 3 different keys in 15 requests, which explains ~350/min (3 x 120) and means all visitors shared those few counters. A fake header goes in front ("fake, client, edge, lb"), so the 3rd from the end is still the real client. Cloudflare's `CF-Connecting-IP` also holds the client IP.
Rejected: reading `CF-Connecting-IP` / `True-Client-IP` (needs custom throttle code, and we cannot prove a client can never send it past Render); DatabaseCache/Redis (would not help: the key itself was wrong).
Revisit when: Render changes its proxy chain (the DEPLOY.md check 6 then fails) or the API moves behind a custom domain/CDN.

## 2026-12-19 — Site is responsive: phone 1 column, tablet (md, 768 px) 2–3 columns, desktop (lg, 1024 px) up to 1152 px wide; the menu moves from the bottom to a top bar from md
Why: the customer's request (developer, 2026-12-19) is phone, tablet and computer; PRD said "responsive, mobile-first", but the code capped every page at `max-w-md` (448 px). A top menu is where desktop users look; the bottom tab bar stays on phones where the thumb reaches it.
Rejected: a separate desktop design or a second set of components (twice the code for 4 pages); keeping the bottom bar on desktop (unusual on a 1440 px screen, wastes height).
Revisit when: the customer sends desktop mockups, or Stage 3 adds the map tab (it may need a wider desktop layout).

## 2026-12-19 — gunicorn on Render: 1 worker x 4 threads, so the 120/min rate limit is real
Why: measured on the live API (https://legenda-api.onrender.com): with Render's default workers, 600 parallel requests got 347 x 200 before 429s started, i.e. ~120 x 3 workers, because DRF's throttle counts in each process's own memory (LocMemCache). With fake X-Forwarded-For on every request: 301 x 200 / 299 x 429, so `NUM_PROXIES=1` is right and spoofing does not help. Threads share one process and one counter; the free instance (512 MB) also fits one process better.
Rejected: DatabaseCache or Redis for the counter (shared across processes, but an extra DB write per request on Neon Free, or another service); lowering the rate to 40/min per worker (requests are not spread evenly, so the real limit would be unpredictable).
Revisit when: one process cannot keep up (paid plan with more CPU), then move the throttle cache to Redis/Key Value.

## 2026-12-19 — Render deploy: Blueprint (`render.yaml`), gunicorn + WhiteNoise, migrations and `seed_demo --if-empty` in the build, Frankfurt, deploy only after CI passes
Why: Render Free has no pre-deploy step and no shell (render.com/docs/free, checked 2026-12-19), so `build.sh` runs collectstatic, migrate and the seed; `--if-empty` keeps admin edits on later deploys. WhiteNoise serves the admin's CSS/JS without a separate static host. `autoDeployTrigger: checksPass` blocks a deploy when GitHub Actions fails (AGENTS.md release rule). Frankfurt is the closest Render region to Tashkent and cannot be changed later. `buildFilter` includes `VERSION`, so a release that only bumps it still redeploys. `check --deploy`: no issues (HSTS subdomains/preload silenced: onrender.com is not our domain). 60 backend tests pass.
Rejected: Render dashboard setup by hand (not repeatable, not reviewable in git); running migrations at app start (two workers could race; a failed migration would crash-loop instead of failing the build).
Revisit when: moving to a paid plan (then use preDeployCommand for migrations) or to a custom domain (HSTS includeSubDomains, ALLOWED_HOSTS).

## 2026-12-19 — Rate limit behind Render's proxy: `NUM_PROXIES=1`, verified after deploy
Why: without it DRF uses the whole X-Forwarded-For header as the client key, which a client can fake to dodge the 120/min limit. Render's docs do not say how X-Forwarded-For is built (searched 2026-12-19), so DEPLOY.md has a test: 125 requests with fake X-Forwarded-For must end in 429.
Rejected: trusting REMOTE_ADDR (behind the proxy every visitor would share one IP and one limit).
Revisit when: the post-deploy test shows 200 for all 125 requests (then the proxy count is wrong) or Cloudflare is put in front.

## 2026-12-19 — Neon password is not reset; the Neon account is deleted after the project (developer's decision, overrides the open TODO)
Why: developer: the database holds only invented demo data, and the account will be deleted when the work is done. Checked before closing the TODO: the real connection string is in no commit (`git log --all -p`: no Neon host, no `npg_` password) and not in `ai-log/` or `docs/`, so it was never published in the public repo.
Rejected: resetting the password now (AGENTS.md rule "if a secret was ever committed, rotate it" does not apply: it was never committed).
Revisit when: the connection string is ever pasted into a committed file or chat log, or real (non-demo) data is stored in Neon.

## 2026-12-19 — Missing store pages: accept HTTP 200 + `noindex` (Next.js streaming behavior), not a true 404
Why: all 24 store pages (12 stores x 2 languages) are prerendered; an unknown slug streams the shared shell first, so `notFound()` can no longer change the status. Next.js adds `<meta name="robots" content="noindex">` (verified with curl), so search engines do not index it, and the visitor sees the localized 404 page.
Rejected: checking the slug in `proxy.ts` before rendering (needs an API call on every store request, which wakes the sleeping Render server and slows real store pages).
Revisit when: an SEO audit flags soft 404s, or the store list becomes available to the proxy without an API call.

## 2026-12-19 — Catalog typo search: the browser calls Django directly, allowed by CORS (django-cors-headers 4.9.0)
Why: the catalog filters the prerendered list in the browser; only when nothing matches (e.g. "pasoo") does it ask `GET /api/v1/stores?q=`. A direct call keeps Django's per-IP rate limit (120/min) per visitor. CORS is limited to `/api/`, GET/OPTIONS and the site's own origin (`DJANGO_CORS_ALLOWED_ORIGINS`; localhost:3000 by default). The API address is public anyway, so `NEXT_PUBLIC_API_URL` holds no secret. Checked: OPTIONS from localhost:3000 gets the header, another origin does not (3 tests); in a 360 px emulated browser "pasoo" shows Passo.
Rejected: a Next.js route handler as a proxy (no CORS needed, but every visitor would reach Django from Vercel's few IPs and share one rate limit, see the 2026-12-18 throttle entry).
Revisit when: the API needs a secret key, or the site and API move under one domain.

## 2026-12-19 — CI builds the site against a real Django API with demo data
Why: pages are prerendered at build time from the API (`use cache`), so `next build` needs a running API. The frontend job starts postgres:18, runs `migrate` + `seed_demo` + `runserver`, waits for `/health`, then lints, tests and builds. This also catches a mismatch between the API shape and the site before deploy.
Rejected: mocking the API in CI (faster, but a renamed API field would pass CI and break the live site); making data pages fully dynamic (no prerender, so the site would wait for a sleeping Render server).
Revisit when: the build needs data that the demo seed does not create, or CI time grows past a few minutes.

## 2026-12-19 — Site data cache: refresh after 1 hour in the background, keep the old copy up to 30 days
Why: Render Free sleeps after 15 minutes and wakes in ~1 minute (ARCHITECTURE 5.1). With the built-in `hours` profile (expire 1 day) the first visitor after a quiet day would wait for the API. `cacheLife({ stale: 300, revalidate: 3600, expire: 30 days })` always serves a saved copy and refreshes it behind the scenes; a failed refresh throws, so an error is never cached over good data. Tags (`stores`, `store:<slug>`, ...) let Django refresh one store at once in Stage 4.
Rejected: no cache / `fetch` on every request (blank page while Render wakes); the `max` profile (30-day revalidate: an edited price would show only after the Stage 4 webhook, with no hourly safety net).
Revisit when: the site moves to a backend that does not sleep, or data must be fresher than 1 hour without the webhook.

## 2026-12-18 — uz/ru on the site with Next.js built-ins (`app/[locale]`, `next/root-params`, JSON dictionaries), not next-intl (supersedes the next-intl line in ARCHITECTURE.md section 2)
Why: Next.js 16.5.3 (checked with `npm view` on 2026-12-18) documents this pattern in its own i18n guide and ships `next/root-params`, so any server component can read the language without a library. The site has 2 languages and ~30 UI strings; no plurals or ICU formats are needed yet. One dependency fewer means nothing to break with Cache Components, which create-next-app 16.5 turns on by default. Build checked: /uz and /ru prerender as static pages.
Rejected: next-intl 4.17.4 (more features: plurals, formatting, typed keys, client hooks; another library to learn and keep compatible with each Next.js release).
Revisit when: client components need many translations, or plural/number formatting rules grow beyond a few strings.

## 2026-12-18 — CI tests run on GitHub Actions against a throwaway postgres:18 service, not Neon
Why: a service container is created and dropped for each run, needs no secret in GitHub, and keeps CI from touching Neon's compute hours. Locally the 4 seed tests took 188 s against Neon over the internet; a local container removes that network delay. Postgres 18 and Python 3.14 match Neon dev and the local venv. `makemigrations --check` fails the run if a model change has no migration.
Rejected: a Neon "ci" branch (needs a DATABASE_URL secret in GitHub and uses free compute hours); SQLite in CI (no pg_trgm, so the search tests could not run).
Revisit when: tests need Neon-only features, or the deploy pipeline (Stage 2) should block on this check.

## 2026-12-18 — Store list has no pagination and includes `search_text`
Why: the demo has ~12 stores (~3 KB of JSON); the site loads the whole list once and searches it in the browser (ARCHITECTURE 5.2). Sending the server-built `search_text` means the browser only normalizes the query, so Python stays the single place that builds a store's search text. `?q=` empty means "no search", not "no results".
Rejected: page-number pagination (the browser search would see only one page); sending `keywords` and rebuilding the text in TypeScript (a second copy of the logic that could drift).
Revisit when: the mall has more than ~200 stores or the list grows past ~50 KB.

## 2026-12-18 — API returns both languages (`*_uz` and `*_ru`) in one response; no ?lang= parameter
Why: Next.js caches each page once and switches uz/ru on the client; one response per URL keeps one cache entry. The data is small (1 floor, ~12 stores), so the extra language costs a few KB. Paths follow ARCHITECTURE.md section 4 (`/api/v1/...`, no trailing slash).
Rejected: `?lang=uz|ru` (two cache entries per URL and two calls from the bot); the `Accept-Language` header (caches and CDNs often ignore it).
Revisit when: content grows to hundreds of stores or a third language is added.

## 2026-12-18 — GET /health does not touch the database; public API throttled at 120 requests/min per IP
Why: Render and uptime pings hit /health every few minutes; a DB query would keep Neon awake and burn the free compute hours. The version comes from the repo VERSION file, so it cannot drift. 120/min per anonymous IP is far above one visitor's use (a page makes ~3 calls) but stops a simple scraper or loop from exhausting Neon and Render.
Rejected: a DB check in /health (honest "DB is up" signal, but costs compute; can be added as a separate /health/db later); no throttling (AGENTS.md requires rate limits on public endpoints).
Revisit when: Next.js server-side calls all come from one Render/Vercel IP and hit the limit; then exempt that IP or use a key for the site.

## 2026-12-18 — Search: normalize to Uzbek Latin, then substring match or pg_trgm word similarity >= 0.4
Why: Uzbek Latin is the site's main script, so Cyrillic is mapped to it (ў->o, қ->q, х->x, apostrophes dropped: "Ўзбекистон" = "O'zbekiston" = "ozbekiston"). Measured word_similarity: one-letter typos 0.56-0.71 ("adidaz", "addidas", "zarra"), unrelated words 0.00, so 0.4 separates them. 30 tests pass.
Rejected: Russian-style transliteration (х->kh, ж->zh; does not match how Uzbek Latin writes the same words); PostgreSQL full-text search (made for long texts and word stems, not short names with typos); Meilisearch/Elasticsearch (another service to host for 12-50 stores).
Revisit when: Real users' searches with no results (Stage 6 analytics) show missed spellings; then add keywords or tune the threshold.

## 2026-12-17 — Mall data model rules: one zone per store, single MallInfo row, untranslated brand name, DB-level checks
Why: TZ shows each store at one place on the map, so Zone.store is one-to-one. MallInfo is always pk=1. Brand names (e.g. "Adidas") are written the same in uz and ru, so Store.name is one field; descriptions, product names and promotion texts have _uz/_ru pairs. Rules that must never break are database constraints (zone code unique per floor, promotion ends after it starts), so even code that skips validation cannot break them. 17 tests pass.
Rejected: Store on several zones (no such case in TZ or the demo); name_uz/name_ru for stores (double work for tenants).
Revisit when: A real store occupies two zones or two floors, or a brand uses a different name in Russian.

## 2026-12-17 — Local development and tests use Neon's direct host, not the "-pooler" host
Why: With the pooler host, `manage.py test` could not drop `test_neondb` ("being accessed by other users"): PgBouncer keeps its own connection open. The direct host fixed it; 6 tests pass.
Rejected: Pooler host locally (breaks the test runner); local PostgreSQL (see the 2026-12-17 Neon entry).
Revisit when: Render deploy (Stage 2): choose pooler or direct for prod by connection count; settings already turn off server-side cursors for a "-pooler" host.

## 2026-12-17 — Custom User model (AbstractUser) with roles as Django Groups
Why: Swapping AUTH_USER_MODEL after the first migration is very hard, so accounts.User was created before it. Groups give admin-editable roles and work with Django permissions; a data migration creates superadmin, content_manager, tenant, analyst.
Rejected: A `role` choice field on User (one role per user and a second permission system next to Django's); the default auth.User (no place for store and telegram_id).
Revisit when: A role needs rules that groups and permissions cannot express (e.g. per-object access beyond "own store").

## 2026-12-17 — Stack: Django API + Next.js public site
Why: Developer's choice from two options. The developer knows Django and wants to learn React; the TZ suggests Next.js/React. Cached Next.js pages also open while the Render server sleeps. Versions and libraries: ARCHITECTURE.md section 2.
Rejected: Django templates + HTMX (one project and one deploy, easier to fit the deadline, but no React and the site waits about 1 minute when Render sleeps).
Revisit when: The catalog page does not work in Next.js by the end of Stage 2 (2026-12-20).

## 2026-12-17 — Telegram bot runs inside Django on Render Free, by webhook (OPEN_QUESTIONS #23)
Why: Developer's choice. One project, one deploy and one database shared with the site. Accepted cost: the first reply after the server sleeps takes about 1 minute; before a demo we open `/health` to wake it.
Rejected: A Python function on Vercel (may avoid the long wake-up, but speed was not measured and it needs a separate deploy and its own database access).
Revisit when: The slow first reply hurts the demo or real users.

## 2026-12-17 — Tenants get a web cabinet first; bot editing only if time allows (OPEN_QUESTIONS #29)
Why: Developer's choice. A cabinet based on Django admin carries the least risk: login, permissions and forms already exist. The TZ allows "bot or cabinet".
Rejected: Bot only (photo and product dialogs take longer to build); both as a must (too much work for the deadline).
Revisit when: All stages are finished before the deadline, or tenants do not use the cabinet.

## 2026-12-17 — Deadline is 2026-12-27; CSV import becomes "if time allows" (changes the CSV part of the 2026-12-15 #19 entry)
Why: Developer set the date and approved the plan in STAGES.md: 11 days x 4 hours = about 44 hours, with only 3 hours of buffer. Order of the optional list: CSV import, admin 2FA, tenant mode in the bot, map route. This keeps the #28 rule: route is dropped first, then 2FA.
Rejected: 2026-12-31 (about 56 hours, more buffer); 2026-12-24 (about 28 hours, too little for the TZ MVP); no fixed deadline.
Revisit when: Stage 3 is not finished by the end of 2026-12-22; then Stage 6 is simplified as STAGES.md says.

## 2026-12-17 — Both databases, dev and prod, are on Neon; no Docker
Why: Developer's decision: build as ARCHITECTURE.md says. Dev and prod run the same kind of database and stay separate (TZ 6). Docker is not needed by Render or Vercel and would cost time before the deadline.
Rejected: Local PostgreSQL 17 for dev (it is installed, works offline and is faster for tests, but the developer chose to keep the plan); Docker (needs WSL, disk space and time).
Revisit when: The Neon free limit or a slow connection blocks development or tests.

## 2026-12-15 — Free hosting set approved: Vercel Hobby, Neon Free, Cloudflare R2, Render Free
Why: Developer approved the recommendation in RESEARCH.md section 5: $0 per month, limits checked on official pages on 2026-12-15. Known cost: Django on Render sleeps after 15 minutes idle and takes about 1 minute to wake.
Rejected: Paid hosting (Railway Hobby, VPS); see RESEARCH.md 3.3 for the other free options.
Revisit when: R2 turns out to need a card the developer does not have, the cold start hurts the demo, or the project becomes commercial.

## 2026-12-15 — No admin approval for any tenant change (supersedes the "price changes" entry below; deviates from TZ sections 4 and 5)
Why: Developer's decision: tenants publish products, prices, promotions, texts and photos on their own store page directly. ASSUMPTION, to limit the risk: the audit log is written from the MVP (TZ requires it) and an admin can hide wrong content afterwards; a convenient admin log view and notifications come later.
Rejected: Approval for everything (TZ) or for everything except price (previous entry).
Revisit when: Wrong, misleading or illegal content appears, or the customer insists on the TZ acceptance rule "unapproved data is not public".

## 2026-12-15 — Map: red pin plus coloured zone, with an "I have arrived" button that opens the store page
Why: Developer's decision. It covers both the voice message (red dot) and the TZ (colour highlight); the button ends the search and leads to the store's products and promotions. It works without the route feature.
Rejected: Red pin only (misses the TZ acceptance criterion).
Revisit when: Visitors want the store page before they arrive; it is also reachable from the catalog.

## 2026-12-15 — Tenant price changes go live without admin approval (deviates from TZ section 5)
Why: Developer's decision. Voice message 2 says stores update prices themselves; waiting for approval leaves old prices on the site. Every change is still written to the audit log. ASSUMPTION: new products, promotions, texts, photos and contacts still need approval.
Rejected: Approving every change as the TZ says (slow, more admin work).
Revisit when: Wrong or misleading prices appear, or the customer insists on full moderation.

## 2026-12-15 — If time runs out, drop the route first, then 2FA (changes the 2FA part of the #19 entry below)
Why: Developer's decision: a working demo matters most. Nothing depends on the route, and the demo holds only made-up data.
Rejected: Dropping analytics or CSV import first.
Revisit when: Real users or real personal data appear: 2FA for admins is then required (TZ section 7).

## 2026-12-15 — Home page opens with the mall's look and atmosphere, then the menu; store marked with a red pin
Why: Developer's decision, matches voice messages 1-2 (show the mall's level, photos, drone video, red dot on the map). The TZ asks for colour highlighting of the store zone; whether to add it is open (OPEN_QUESTIONS #26).
Rejected: A home page that starts with store cards.
Revisit when: Users cannot reach key information in 2-3 taps (TZ acceptance criterion).

## 2026-12-15 — Hosting must be free ($0); Railway dropped (supersedes the "$5/month" part of the 2026-12-13 stack constraints entry)
Why: Developer's decision. Candidates: Vercel Hobby, Neon Free, Cloudflare R2, Render Free for Django (RESEARCH.md 3.2-3.5, limits checked on official pages 2026-12-15). Accepted cost: the Django server sleeps after 15 minutes and takes about 1 minute to wake. Where the bot runs is still open (OPEN_QUESTIONS #23); the final hosting choice is made in Phase 3.
Rejected: Railway Hobby ($5/month) and a VPS (both paid).
Revisit when: The cold start hurts the demo, a free limit is reached, or a real (commercial) customer uses it: Vercel Hobby is non-commercial only.

## 2026-12-15 — Demo mall name is "Legenda Mall" (supersedes the name part of the 2026-12-13 mockups entry)
Why: Developer's choice; the assignment asks for a made-up name. Two web searches found no mall with this name in Tashkent. Customer TZ, brainstorm notes and old log entries keep the old name because they are history.
Rejected: Keeping "Poytaxt" (comes from the customer's TZ, may be a real name).
Revisit when: The customer supplies the real brand, or a mall with this name opens in Uzbekistan.

## 2026-12-15 — 2FA and CSV import are built; 99.5% uptime and daily backup stay a plan in DEPLOY.md (OPEN_QUESTIONS #19)
Why: Developer confirmed the assumption. It keeps the 1-2 week deadline realistic, and a sleeping free server cannot promise 99.5%.
Rejected: Dropping all four (moves away from the TZ); building all four fully (too much work, not achievable on free hosting).
Revisit when: The project moves to paid hosting or a real customer.

## 2026-12-13 — Mini App mockups use tcmall.uz visual language, demo name "Poytaxt"
Why: Developer asked to use https://tcmall.uz/en as the design reference. Taken: navy #1A212F, copper #BC7D6B, blush #F7F2F0, serif display + geometric sans, pill buttons, circle icon buttons. Their logo and name are not copied; PRD v0.2 demo name "Poytaxt" is kept. Copper text darkened to #95594A for 4.5:1 contrast.
Rejected: Three unrelated looks (first draft: Marmar / Tungi butik / Galereya) — replaced after the reference arrived.
Revisit when: The stakeholder confirms the real mall brand, or supplies a brand book.

## 2026-12-13 — Developer constraints for the stack: Django backend, learn frontend, hosting up to $5/month
Why: Developer's answer in Phase 2: knows Python/Django, wants to learn frontend; free hosting preferred, paid allowed up to $5/month. RESEARCH.md section 5 recommends Django + DRF + Next.js + aiogram on Vercel Hobby + Railway Hobby ($5) + Neon Free + Cloudflare R2. Final stack decision is made in Phase 3.
Rejected: All-TypeScript stack (Next.js + Payload): the developer would learn backend and frontend from zero in 1–2 weeks; Render Free for Django: sleeps after 15 minutes, ~1 minute cold start hurts the bot.
Revisit when: Railway usage goes over the $5 credit, or the developer chooses another frontend.

## 2026-12-13 — Scope: customer TZ MVP plus in-map route as Should (confirms the PRD v0.2 entry below)
Why: Developer chose this on 2026-12-13. The TZ is the customer's written spec; the route was the developer's wish from brainstorm round 2 and nothing depends on it, so it is safe to build last or drop.
Rejected: TZ only (drops the developer's route idea); brainstorm scope with bot marketplace and payment (contradicts the TZ).
Revisit when: The deadline is at risk (drop the route first), or the customer confirms marketplace economics.


## 2026-12-13 — PRD v0.2 follows the customer's TZ v1.0 MVP (pending developer confirmation, OPEN_QUESTIONS #18)
Why: The customer's written TZ (23.11.2026) puts marketplace and payment in stage 3 ("not in MVP without confirmed economics", payment after legal check) and QR routing in stage 2. A written spec outranks our reading of voice messages.
Rejected: Keeping the brainstorm scope (bot marketplace + payment + route in v1) — contradicts the customer's spec and is larger than the 1–2 week deadline.
Revisit when: The developer chooses otherwise in #18, or the customer confirms marketplace economics.


## 2026-12-13 — First version: marketplace inside a Telegram bot (supersedes "Telegram bot for stores, no marketplace")
Why: Developer clarified in brainstorm round 2: buyers purchase products through the bot, stores sell through it, and online payment is for these purchases. Separate web/mobile marketplace apps come later.
Rejected: No marketplace in v1 (previous entry); a web marketplace in v1 (more UI work than a bot).
Revisit when: Bot usage shows buyers want a web catalog with checkout, or the customer rejects Telegram.

## 2026-12-13 — Payment phrase means both online payment and responsive design (supersedes the payment entry below)
Why: Developer added responsive design to their reading; both are now requirements.
Rejected: Only one of the two readings.
Revisit when: The customer confirms the meaning.

## 2026-12-13 — Build order: website core, map, admin, promotions, bot (stores, buyers), payment, route
Why: Steps 1–4 give a complete site to show; the bot needs stores created in admin first; payment needs a merchant contract (test mode for demo); in-mall routing is the hardest and nothing depends on it.
Rejected: Bot first (no stores to sell yet without admin); routing early (high risk for the 1–2 week deadline).
Revisit when: The customer says the bot marketplace matters more than the website.


## 2026-12-13 — Interpret "to'lov moslashgan" as online payment (developer override)
Why: Developer decided the customer means online payment (Uzcard, Humo, Apple Pay, Google Pay, Visa, Mastercard). The AI's reading of the transcript leaned to "to'liq moslashgan" (fully responsive), because the sentence is about phones, tablets and computers. Developer instruction wins; recorded as ASSUMPTION, open question #1 and #12.
Rejected: Responsive-only reading (kept as a requirement anyway, not as the meaning of this phrase).
Revisit when: The customer confirms, or the payment object (#12) cannot be defined without a marketplace.

## 2026-12-13 — First version: Telegram bot for stores, no marketplace
Why: Developer's scope choice in brainstorm round 1; the customer called the marketplace a "future" idea.
Rejected: Full marketplace (cart, orders, delivery) in v1, too big for a 1–2 week deadline.
Revisit when: Customer asks for online orders, or the payment question (#12) needs a cart.

## 2026-12-13 — Languages: Uzbek and Russian at launch
Why: Developer's choice; covers the main audience of a mall in Uzbekistan.
Rejected: Uzbek, Russian and English from day one (more content and translation work).
Revisit when: Customer confirms tourists or foreign tenants are a target.

