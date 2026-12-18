# Lessons

One line per mistake that was corrected or gotcha that was found, plus the rule
that prevents it next time. Newest first.

<!--
- YYYY-MM-DD — <what happened> → Rule: <what we do from now on>
  e.g. 2026-12-20 — Deploy failed because .env was missing on the server → Rule: every new env var goes into .env.example in the same commit.
-->

- 2026-12-19 — A headless screenshot with `--virtual-time-budget` showed the typo search stuck on "Searching…": virtual time does not wait for a real network answer → Rule: check network-driven UI with a real wait (CDP script: navigate, sleep, read innerText), not with virtual time.
- 2026-12-19 — create-next-app's own `.gitignore` has `.env*`, which silently hid `frontend/.env.example` from git → Rule: after scaffolding a tool, run `git status` and check that every new `.env.example` is listed.
- 2026-12-18 — AI wrote guessed times in the session journal (00:05 instead of the real 23:13) → Rule: take the time from `date` or the raw log, never estimate it.
- 2026-12-17 — Django tests failed at teardown through Neon's "-pooler" host: PgBouncer kept a connection to the test database → Rule: run local work and tests on the direct (non-pooler) host.
- 2026-12-17 — An example DATABASE_URL with "..." and a placeholder password was copied into .env word for word, so the host could not be resolved → Rule: never show a shortened secret as an example; tell the developer to copy the full value from the provider dashboard and check its parts with a script that hides the password.
- 2026-12-17 — The Neon connection string was pasted into .env.example and then moved to .gitignore; both files are committed → Rule: real values go only into `.env`; `.env.example` holds `NAME=` with an empty value; `.gitignore` holds only ignore patterns.
- 2026-12-13 — Brainstorm decided marketplace + payment in v1 from voice messages; the customer's written TZ then put both in stage 3 → Rule: before locking scope, ask whether the customer has any written spec, and treat a written spec as stronger than our reading of voice notes.
