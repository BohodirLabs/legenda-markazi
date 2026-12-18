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
