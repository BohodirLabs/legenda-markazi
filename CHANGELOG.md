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

## 2026-12-25 — Telegram bot (0.5.0)
Source: developer, 2026-12-17 (docs/STAGES.md, Stage 5); goal "find a store without opening the site" (customer TZ, PRD F7)

### Added
- Telegram bot in Uzbek and Russian: the person picks a language once and can change it from the menu.
- Store search in the bot: type a name in Latin or Cyrillic, one typo is fine, or pick a category.
- Store card in the bot: floor and zone, hours, phone, Telegram and running promotions, with "Show on map" and store page buttons.
- Map, promotions, address and contacts from the bot's menu.
- The bot answers up to 30 messages a minute from one chat; the rest are ignored.
- The bot keeps only the Telegram id and the language; answered messages are deleted after about 2 days, at the next message.

## 2026-12-24 — Tenant cabinet and promotions (0.4.0)
Source: developer, 2026-12-17 (docs/STAGES.md, Stage 4); goal "a tenant changes a price and it shows on the site at once" (customer TZ, PRD F6)

### Added
- Tenants log in to the admin and see and edit only their own store, its products, photos and promotions.
- Audit log: every content change records who, when, which field, the old and the new value; nobody can edit it.
- Content manager role: hides and shows stores, products and promotions, each action in the audit log.
- Promotions list (`/promotions`) and a page for each promotion, with a link in the menu.
- A save in the admin refreshes the matching site pages within seconds (checked live: new price on the site about 5 s after saving).
- Image uploads accept only real JPG, PNG or WebP files up to 5 MB.
- The API server warns once in its log at startup when the cache refresh address or secret looks wrong.

### Changed
- Admin login locks a username for 15 minutes after 5 wrong passwords from the same IP.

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
