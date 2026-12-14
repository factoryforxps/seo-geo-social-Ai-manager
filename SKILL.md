---
name: seo-geo-social-Ai-manager
description: Overseas social-media GEO/SEO AI manager. Drives the Ego Lite browser to discover, assess, create/complete, verify, and maintain overseas social and backlink profiles for off-page SEO, GEO entity consistency (NAP + sameAs), and a cross-linked social matrix. Triggers on requests to build backlinks, register social accounts, build an entity/sameAs footprint, audit profile consistency, or run an overseas social matrix for a brand. The user supplies three things: a Google/Gmail account, the Ego Lite browser, and the target brand/company website info. The Skill produces a status tracker, a sameAs JSON-LD patch proposal, and a follow-up checklist. It does not post spam, does not fabricate missing fields, does not bypass CAPTCHA or platform terms, and does not auto-publish website schema without human approval.
---

# SEO · GEO · Social AI Manager

## 1. What this Skill does

Through the **Ego Lite browser**, this Skill manages an overseas brand footprint across social media and backlink platforms. Its core task is **discovery, assessment, creation/completion, verification, and maintenance of digital assets** — not blind bulk registration:

- **Off-page SEO**: register/complete profiles and link back to the official website (profile link + backlink signal).
- **GEO / entity consistency**: keep NAP (Name / Address / Phone / Website) identical on every platform, then produce a `sameAs` JSON-LD patch proposal for the official site so the brand entity can close the loop.
- **Social matrix**: set up the four main accounts (Facebook, Instagram, YouTube, LinkedIn) and cross-link them; community platforms get value-first content before any link.

Deliverables: a status tracker, a `sameAs` structured-data patch proposal (not an auto-published overwrite), and a follow-up checklist that reminds the customer to finish the rest of the GEO/SEO registration.

## 2. What the user must provide (three things)

Stop and ask for anything missing. Do **not** guess or invent fields.

| # | Requirement | Details |
|---|---|---|
| 1 | Google / Gmail account | One Google/Gmail account used to sign up across platforms. Credentials stay in the browser/manager; never write the password into files, logs, or messages. |
| 2 | Ego Lite browser | Installed and reachable by the AI. Confirm it can open a page before starting. |
| 3 | Target brand / company website info | Fill `templates/brand-info-pack.md`: legal/brand name, website, public email, WhatsApp number, core keywords, bio, avatar/logo. Missing fields stay blank (mark `TBD`); do not fill placeholders. |

## 3. Brand consistency rules (NAP + master profile)

1. **Master profile (single source of truth)**: keep one confirmed brand record. Each field is tagged by source (`user_confirmed` / `null`). Unconfirmed data must not be auto-filled; empty fields stay `null`.
2. **Name mapping**: distinguish `legal_name` (legal entity), `brand_name` (external brand), and `display_name` (platform display). If brand and legal name differ, keep a mapping; do not force them to match.
3. **Website**: same official domain; profile links point to the matching product/home page, not a generic redirect.
4. **Public email**: the agreed public inbox only; never expose internal/private mail. The public contact email is not the login credential.
5. **WhatsApp phone**: the agreed number, formatted consistently in E.164 (+country code).
6. **Bio**: naturally include the core keyword; write for humans, avoid keyword stuffing.
7. **Avatar/cover**: same logo/avatar across platforms for recognition; confirm image rights are cleared.

After registration, collect every public profile URL into the tracker and feed only verified, stable, official profile URLs into the `sameAs` array in `templates/sameas-jsonld.md`.

## 4. Platform eligibility and execution workflow

### Step 0 — Collect the brand pack
Fill `templates/brand-info-pack.md`. If a field (website, phone, etc.) is missing, leave it blank and list it in the follow-up checklist instead of inventing it.

### Step 1 — Browser readiness
Launch Ego Lite, confirm it loads and can reach a site. Keep one browser session per run; do not open duplicate sign-up tabs.

### Step 2 — Assess eligibility before acting
For each platform in `references/platforms.md`, check: whether a company/brand account is allowed, the automation allowance, whether phone/email/enterprise verification is required, whether an official website link is permitted, and whether the public page is indexable. Classify the platform as `automation_allowed: yes / limited / no / manual_only`. High-risk platforms produce a manual checklist only; do not auto-register.

### Step 3 — Register by tier (human-in-the-loop)
Follow `references/platforms.md` tier order:
- **Tier 1**: Facebook, Instagram, YouTube, LinkedIn (main accounts, complete profile fully).
- **Tier 2**: B2B / high-value directories and local listings.
- **Tier 3**: content / video / image platforms.
- **Tier 4**: Q&A / community / directory.

For each platform:
1. Open the official registration URL from the checklist.
2. Sign up only after the required authorization/approval; save/confirm recovery detail only as instructed by the user.
3. Complete profile: name, website, email, WhatsApp, bio, avatar, category/location where asked.
4. Copy the public profile URL into the tracker.
5. Record status per the state machine in section 5.

### Step 4 — Matrix cross-linking
- Link the four Tier 1 accounts where the platform allows (FB ↔ IG, YouTube channel, LinkedIn company page).
- Put the website link in every main profile.

### Step 5 — Produce deliverables and reminders
1. Tracker CSV/table: platform, public URL, account, tier, status, date, notes.
2. `sameAs` JSON-LD patch: fill only verified profile URLs into the Organization snippet in `templates/sameas-jsonld.md`; propose a merge patch, do not overwrite existing schema. Publish only after the site owner confirms.
3. Follow-up checklist: which profiles still need content/avatar, which platforms need recovery, and the remaining SEO/GEO tasks the customer should finish (on-page schema, local listing verification, first posts, quarterly re-check).

## 5. Status machine

Each platform moves through: `DISCOVERED → ELIGIBILITY_CHECKED → READY → MANUAL_REQUIRED → IN_PROGRESS → CREATED → PROFILE_COMPLETED → VERIFIED → PUBLISHED_TO_SCHEMA`, with `BLOCKED / SKIPPED / FAILED` as terminal/branch states.

Tracker fields: `platform_id, platform_url, account_type, automation_policy, registration_status, profile_url, verification_method, last_checked, error_reason, next_action, human_approval, sameAs_status, account_owner, authorized_operator`.

Passwords, recovery codes, OTP, session cookies, and private customer data must **never** appear in the tracker; store only a credential reference (`credential_ref`).

## 6. Approval levels

- **L1 (Agent may act alone)**: read profiles, check links, draft copy, generate reports.
- **L2 (authorized action)**: fill public company profile, submit ordinary profile edits — after user authorization and within platform policy.
- **L3 (explicit approval + human confirmation)**: create accounts, accept terms, identity verification, publish public content, modify website code/data, transfer/delete an account.

Providing one Gmail does **not** imply authorization to register and operate on every platform.

## 7. Browser safety and stop conditions

Standard loop: open official page → recognize current page → check login → check for security verification → check for terms/permission → decide if the action is allowed → perform one step → re-read page state → verify result → save record.

Stop and hand off to a human when:
- `captcha_detected` — do not use any CAPTCHA-solving service.
- `identity_verification_required` (phone / email / 2FA / document).
- `account_suspension_detected` — do not retry the blocked branch.
- `unexpected_terms_or_permission` appears.
- `page_state_uncertain` — do not guess or click by fixed coordinates/timers.

Do not rely on fixed coordinates, fixed waits, or a fixed button order; work from page semantics and post-action state confirmation.

## 8. Quality over quantity

- Empty-shell profiles are low value. Finish Tier 1–2 with a real avatar, bio, and a first post/asset before chasing long-tail directories.
- Bio anchor text uses the core keyword naturally, linking to the relevant product page.
- Result quality has three layers: execution success (created/submitted), asset validity (public page exists, info correct), and SEO/GEO value (reasonable entity association, indexation, reference value). Do not track registration count as the only KPI.
- Re-check quarterly: links alive, `rel` attribute changed, profile still active.

## 9. Compliance and safety (hard limits)

- Follow each platform's terms; no bulk spam registrations, no bought/boosted fake engagement; no auto like/follow/comment/DM/mass invite.
- Q&A/community (Reddit, Quora, Stack Exchange): contribute value first; add a link only when relevant, never a bare promo drop; disclose any interest relationship.
- Do **not** bypass CAPTCHA, phone verification, or anti-bot checks. If a platform blocks sign-up, mark it `blocked` and report the reason.
- Never store passwords, recovery codes, or private customer data in files pushed to any repo. Keep logs and screenshots redacted.
- AI-generated profile text and later content must be reviewed by a human before going live; respect platform AI-content labeling.
- Use the customer's own account; the operator does not hold accounts in trust. Record authorization, 2FA, recovery, and handover.

## 10. Output contract

- Report only real URLs returned from the browser; never invent a profile link.
- Keep brand fields exactly as supplied; preserve phone/email/website formatting.
- Distinguish facts (registered, URL captured) from suggestions (next post, pending verification).
- SameAs patch: only verified, public, stable, official entity pages; exclude forum comment links, login/search pages, and temporary verification pages.

## 11. Files

- `examples/example-brake-pad-brand.md` — one worked example: brand pack, profile plan, tracker rows, sameAs output, follow-up checklist.
- `references/platforms.md` — 40-platform checklist by tier with entry URL, value, priority.
- `templates/brand-info-pack.md` — brand NAP, keywords, assets, and account checklist to fill before running.
- `templates/sameas-jsonld.md` — Organization JSON-LD with `sameAs` array to fill.
- `templates/profile-tracker.csv` — tracker skeleton for results.
