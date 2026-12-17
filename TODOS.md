## Now
Phase 3 (Planning) is done; Phase 4 (Build) starts with Stage 1 — Backend foundation (0.1.0).
The Neon account exists; the developer puts the real DATABASE_URL into `.env` (never into .env.example or .gitignore).
Next: create the Django project, read `.env`, connect to Neon dev, then the custom User model before the first migration.

## Open
- [ ] Put DATABASE_URL of the Neon dev database into .env (developer, by hand)
- [ ] Stage 1: Django project, .env and .env.example
- [ ] Stage 1: custom User model with 4 roles (before the first migration)
- [ ] Stage 1: models: mall, floor, zone, category, store, image, product, promotion
- [ ] Stage 1: admin panel
- [ ] Stage 1: transliteration, search_text, pg_trgm search
- [ ] Stage 1: read API and /health
- [ ] Stage 1: seed_demo command: 1 floor, 12 invented stores (uz/ru)
- [ ] Stage 1: tests in GitHub Actions
- [ ] Check by hand: does enabling Cloudflare R2 need a card, does Render allow keep-awake pings
- [ ] Check by hand: other Uzbek mall sites and Telegram bots (RESEARCH 1)
- [ ] Re-export the 3 mockup PNGs in docs/design with the new name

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
