## Now
Phase 4: 0.4.0 live. Stage 5 (Telegram bot): webhook, language, menu, store search and card are on `plot`; the bot is off until TELEGRAM_WEBHOOK_SECRET is set on Render.
Security review done, its three main findings are fixed (limit, cleanup, chat check).
Next: connect the test bot (DEPLOY.md 4b), live check, release 0.5.0. Deadline 2026-12-27 (#30).

## Open
- [ ] Check by hand: does enabling Cloudflare R2 need a card, does Render allow keep-awake pings
- [ ] Check by hand: other Uzbek mall sites and Telegram bots (RESEARCH 1)
- [ ] Re-export the 3 mockup PNGs in docs/design with the new name
- [ ] Store uploaded images in R2 after #31 is answered (until then Render loses them on every deploy)
- [ ] Retake README screenshots: the menu now has a promotions tab
- [ ] Stage 5: low review findings: same store names, line breaks in names, card over 4096 characters, NUL in a store tap (session log 2026-12-25, 22:25)
- [ ] Stage 5: set TELEGRAM_WEBHOOK_SECRET on Render and connect the test bot (DEPLOY.md 4b), then release 0.5.0

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Stage 5: security review of backend/bot; message limit, cleanup and chat check fixed (0.4.0)
- [x] Fork the template (0.0.0)
- [x] Choose a project: projects/mall-portal (0.0.0)
- [x] Brainstorm rounds 1–2 and PRD v0.1 draft (0.0.0)
- [x] Customer TZ v1.0 analyzed, PRD v0.2 draft (0.0.0)
- [x] Scope decided: TZ MVP + route as Should (0.0.0)
- [x] Phase 1 brainstorm (0.0.0)
- [x] Stack constraints answered: Django, learn frontend, up to $5/month, AI card filling (0.0.0)
- [x] Phase 1 re-check: voice messages and TZ, PRD v0.3 (0.0.0)
- [x] Hosting limited to $0, replaces the $5/month limit (0.0.0)
- [x] Demo mall renamed to Legenda Mall in PRD and mockup sources (0.0.0)
- [x] Phase 2 research: docs/RESEARCH.md approved (0.0.0)
- [x] Phase 3 planning: PRD v0.4, ARCHITECTURE.md, STAGES.md, decisions, project README (0.0.0)
- [x] Neon account created (0.0.0)
- [x] Stage 1: Django project, .env settings, Neon connection (0.0.0)
- [x] Stage 1: custom User model, 4 role groups, first migration, tests (0.0.0)
- [x] Stage 1: mall models, User.store link, 17 tests (0.0.0)
- [x] Stage 1: admin panel for mall models, 21 tests (0.0.0)
- [x] Stage 1: transliteration, search_text, pg_trgm search, 30 tests (0.0.0)
- [x] Stage 1: read API (DRF) and /health, 50 tests (0.1.0)
- [x] Stage 1: seed_demo command, 1 floor, 12 invented stores, 54 tests (0.1.0)
- [x] Stage 1: tests on GitHub Actions, first run green (0.1.0)
- [x] Stage 1 released: backend foundation (0.1.0)
- [x] Stage 2: Next.js skeleton, uz/ru routes, design tokens (0.1.0)
- [x] Stage 2: API client, TS transliteration, shared tests (0.1.0)
- [x] Stage 2: home page: hours, search, categories, promotions, contacts (0.1.0)
- [x] Stage 2: catalog: category/floor/promotion filters, in-browser search, typo search via CORS (0.1.0)
- [x] Stage 2: store page: promotions, description, photos, products and prices, call/Telegram, 404 (0.1.0)
- [x] Neon password: not reset, never committed; account deleted after the project (developer, 0.1.0)
- [x] Stage 2: deploy files: render.yaml, build.sh, gunicorn, WhiteNoise, HTTPS settings, DEPLOY.md with rollback (0.1.0)
- [x] Stage 2: Neon prod branch and Render API live, post-deploy checks 1–4 pass (0.1.0)
- [x] Stage 2: site deployed on Vercel (0.1.0)
- [x] Stage 2: responsive layout for tablet and desktop, menu on top from 768 px (0.1.0)
- [x] Stage 2: CORS for the live site, superadmin created (0.1.0)
- [x] Stage 2: rate limit fixed behind Render's proxies, 120/min verified live (0.1.0)
- [x] Stage 2: DJANGO_DEBUG_IP removed on Render (0.2.0)
- [x] Stage 2: site opens while Render sleeps, measured (0.2.0)
- [x] Stage 2 released: public site and first deploy (0.2.0)
- [x] Stage 3: map page, floor plan SVG from the API, store selection, 9 map tests (0.2.0)
- [x] Stage 3: zoom with react-zoom-pan-pinch, zoom to the selected store (0.2.0)
- [x] Stage 3: red pin on the selected store, pinPath tests (0.2.0)
- [x] Stage 3: "Keldim" button, ?store= follows the selection, checked by a click test in Chrome (0.2.0)
- [x] Stage 3: "Xaritada ko'rish" on the store page, mapHref tests, click test in Chrome (0.2.0)
- [x] Stage 3: catalog floor chip opens the map (stretched link), mouse click test (0.2.0)
- [x] Stage 3: keyboard on the map: one Tab stop, arrows, Enter/Space, view follows focus (0.2.0)
- [x] Stray zone A-02 deleted in the live admin (developer, 0.2.0)
- [x] Stage 3: tap and pinch tested on a real phone (developer, 0.3.0)
- [x] Stage 3 released: interactive floor map (0.3.0)
- [x] Stage 4: tenant sees and edits only own store: permissions migration, TenantScopedMixin, 13 tests (0.3.0)
- [x] Stage 4: audit log (who, when, field, old and new value), read-only for everyone, 9 tests (0.3.0)
- [x] Stage 4: content manager hides and shows content, each in the audit log, tenants cannot, 6 tests (0.3.0)
- [x] Stage 4: login lockout with django-axes: 5 tries per username + IP, 15 min, real IP behind Render, 10 tests (0.3.0)
- [x] Independent security review of Stage 4 in a fresh session: 4 findings fixed with tests, spraying accepted (0.3.0)
- [x] Stage 4 security work deployed by hand (Render skipped the auto-deploy); live checks 1–8 pass (0.3.0)
- [x] Stage 4: /promotions list and /promotions/<id> page, menu and links, own 404, 4 tests (0.3.0)
- [x] Stage 4: cache refresh on save: signals, one webhook per save after commit, /api/revalidate with secret, 8 + 4 tests (0.3.0)
- [x] Stage 4: content manager role permissions, Hide/Show actions with audit rows, 6 tests (0.3.0)
- [x] Stage 4: image uploads checked by content: JPG, PNG or WebP, 5 MB, 9 tests (0.3.0)
- [x] Stage 4: REVALIDATE_URL and secret fixed on Render and Vercel, live checks 9–10 pass (developer, 0.3.0)
- [x] Stage 4: startup check of REVALIDATE_URL and secret, 5 tests (0.4.0)
- [x] Stage 4 released: tenant cabinet and promotions (0.4.0)
- [x] 0.4.0 deploy: no startup config warning in the Render log (developer, 0.4.0)
- [x] Second Vercel project legenda-markazi deleted (developer, 0.4.0)
- [x] Test and prod Telegram bots created in BotFather (developer, 0.4.0)
- [x] Stage 5: bot webhook with secret header, each update handled once, 7 tests (0.4.0)
- [x] Stage 5: bot library chosen: C, plain Bot API (developer, 0.4.0)
- [x] Stage 5: language choice and main menu in uz and ru, answers inside the webhook response, 9 tests (0.4.0)
- [x] Stage 5: store search by name and category, store card, "show on map", 9 tests (0.4.0)
