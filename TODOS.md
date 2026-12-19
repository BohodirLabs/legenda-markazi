## Now
Phase 4, Stage 2 (0.2.0): API live (legenda-api.onrender.com), site live and responsive (legenda-mall.vercel.app); typo search on the live site fails until CORS is set.
Next: CORS (DEPLOY.md step 4), superadmin (step 5), then the rate limit (~350/min instead of 120) and the "Render asleep" check; then release 0.2.0.
Developer: set DJANGO_CORS_ALLOWED_ORIGINS on Render; decide on the temporary /debug/client-ip endpoint; show the desktop layout to the customer.

## Open
- [ ] Check by hand: does enabling Cloudflare R2 need a card, does Render allow keep-awake pings
- [ ] Check by hand: other Uzbek mall sites and Telegram bots (RESEARCH 1)
- [ ] Re-export the 3 mockup PNGs in docs/design with the new name
- [ ] Stage 2: CORS and superadmin (DEPLOY.md steps 4–5)
- [ ] Stage 2: rate limit on Render lets ~350/min through instead of 120: measure where the client IP comes from

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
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
