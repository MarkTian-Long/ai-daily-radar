# Changelog

## 1.1.0 — 2026-12-29

- Freeze the initial selection, reconsider rejected and merged material and check the evidence behind retained headlines. Keep research eligibility separate from news placement.
- Separate late arrivals and uncertain availability from editorial omissions. Include a compact review result in the existing source observation and sample it at the weekly review.
- Document the architecture and daily workflow. Add offline checks for count integrity and cutoff handling. Keep the source registry, output limits and schedules unchanged.

## 1.0.0 — 2026-12-29

- Give the combined briefing one source registry and a verification policy. Check five curated supplements after collecting two primary inputs. Separate discovery from corroboration.
- Expand coverage to typically 10–20 events and up to three deeper analyses. Provide decision-ready P0 and P1 suggestions, retaining historical IDs and reserving RADAR for other discovery paths.
- Add cross-domain replay cases, weekly sampling and a 30-day review with explicit missing-data limits. No storage service, crawler or autonomous writes.
- Keep the existing morning schedule, optional standalone profiles and independent learning task.

## 0.3.0 — 2026-12-24

- Default to one 08:10 briefing with independent source verification, at most three highlights and one optional research index (two P0 and three P1 at most).
- Retain standalone tasks as alternatives. Separate the optional 08:30 lesson from news delivery.
- Document migration, failed-source behavior, trial identifiers and private history boundaries.

## 0.2.0 — 2026-11-06

- Synced the reusable Follow Builders and AIHOT prompts with their current ChatGPT daily-task rules; preserved separate data sources and coverage boundaries.
- Added post-report Blog research candidates (0–5) with published-article/backlog cross-check and **no automatic GitHub writes** before a user's explicit approval.
- Added AIHOT Markdown emphasis validation and clarified that B coverage requires a successful Hot Topics/Daily lookup.
- Kept current AIHOT canonical aihot.news instead of reviving a redirected legacy domain.
- Preserved the existing 08:00 / 08:10 schedules; created no second automation.

## 0.1.0 — 2026-09-21

- Extracted two long-running daily AI intelligence workflows into a reusable public structure.
- Added machine-readable `manifest.yaml`, `AGENTS.md`, and `SKILL.md`.
- Parameterized user-specific schedule/language assumptions.
- Preserved Follow Builders upstream-sync, freshness, cross-day dedup and podcast zero-window fallback rules.
- Preserved AIHOT REST cursor integrity, webpage fallback, event-level dedup and A/B/C coverage grading.
- Switched AIHOT references to the current canonical `aihot.news` contract.
- Added third-party and redistribution boundaries.
- Clarified that AIHOT grade A means completeness of the queried public pool/window, not the entire AIHOT database or the whole web.
- Added `llms.txt` and a full English README for easier agent/human discovery.
