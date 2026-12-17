# Lessons

One line per mistake that was corrected or gotcha that was found, plus the rule
that prevents it next time. Newest first.

<!--
- YYYY-MM-DD — <what happened> → Rule: <what we do from now on>
  e.g. 2026-12-20 — Deploy failed because .env was missing on the server → Rule: every new env var goes into .env.example in the same commit.
-->

- 2026-12-17 — The Neon connection string was pasted into .env.example and then moved to .gitignore; both files are committed → Rule: real values go only into `.env`; `.env.example` holds `NAME=` with an empty value; `.gitignore` holds only ignore patterns.
- 2026-12-13 — Brainstorm decided marketplace + payment in v1 from voice messages; the customer's written TZ then put both in stage 3 → Rule: before locking scope, ask whether the customer has any written spec, and treat a written spec as stronger than our reading of voice notes.
