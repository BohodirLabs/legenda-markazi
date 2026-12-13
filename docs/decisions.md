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

