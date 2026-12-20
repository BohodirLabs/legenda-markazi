# Changelog

Notable changes to this project. Newest first. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versions: [SemVer](https://semver.org/).

<!--
Every release (end of a stage) gets one entry. The version in parentheses equals the VERSION file.

## YYYY-MM-DD — Short description (X.Y.Z)
Source: <who asked>, <date> (<their words or the reason>)

### Added
- One item per bullet; the first line stands alone.
### Changed
### Fixed
### Removed

Then: git tag -a vX.Y.Z -m "Short description" && git push --tags
-->

## 2026-12-20 — Interactive floor map (0.3.0)
Source: developer, 2026-12-17 (docs/STAGES.md, Stage 3); "Keldim" and the red marker: PRD F4 (customer TZ 3, 6)

### Added
- Map page (`/uz/map`, `/ru/map`): the floor plan is drawn from the zones in the admin, each store in its own zone.
- Click or tap a store: its zone turns copper and a red pin drops onto it; the side panel shows floor and zone.
- Zoom: pinch and drag on phones, +/- and reset buttons, Ctrl + mouse wheel on computers.
- Links that open the map on a store (`?store=<slug>`) zoom to that store; the link follows the store you pick.
- "Keldim" button: clears the highlight and opens the store page; "back" returns to a clean map.
- "Show on map" button on the store page, and the floor chip on catalog tiles opens the map.
- Keyboard: Tab enters the plan once, arrows move between stores, Enter or Space selects.
- Map tab in the menu.

### Changed
- Catalog tiles: the whole tile still opens the store, the floor chip is now a separate link to the map.

## 2026-12-20 — Public site and first deploy (0.2.0)
Source: developer, 2026-12-17 (docs/STAGES.md, Stage 2); responsive layout: customer's request via the developer, 2026-12-19

### Added
- Public website in Uzbek and Russian (Next.js) at https://legenda-mall.vercel.app.
- Home page: opening hours, search, categories with store counts, active promotions, address and contacts.
- Store catalog: filters by category, floor and "with promotions", instant search in Latin or Cyrillic.
- Typo search in the catalog: when nothing matches (e.g. "pasoo"), the site asks the API and offers "Passo".
- Store page: promotions, description, photos, products with prices, call and Telegram buttons, 404 for unknown stores.
- Pages are served from a saved copy and refreshed hourly, so the site opens while the API is asleep.
- Layout for phone, tablet and desktop: 1 to 4 columns, the menu moves to the top from 768 px.
- API deployed on Render (https://legenda-api.onrender.com) with the Neon `prod` database.
- Deploy guide with post-deploy checks and rollback steps (`docs/DEPLOY.md`).

### Fixed
- The API rate limit counted Render's proxies instead of the visitor; it is now 120 requests per minute per visitor.

## 2026-12-18 — Backend foundation (0.1.0)
Source: developer, 2026-12-17 (docs/STAGES.md, Stage 1)

### Added
- Django project with settings from `.env` and PostgreSQL on Neon.
- Custom User model and four role groups: superadmin, content manager, tenant, analyst.
- Mall models: mall info, floors, map zones, categories, stores, photos, products, promotions.
- Admin panel for all mall content.
- Store search in Latin, Cyrillic and with one wrong letter (transliteration + pg_trgm).
- Read-only API under `/api/v1/`: mall, categories, floors, stores, store card, promotions.
- Hidden stores and ended or future promotions never appear in the API.
- `GET /health` with the app version.
- Rate limit on the public API: 120 requests per minute per IP.
- `seed_demo` command: invented demo mall with 1 floor, 12 stores, 3 promotions (uz/ru).
- Tests on GitHub Actions for every push (54 tests).
