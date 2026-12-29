---
name: ai-daily-radar
description: Combine two primary news inputs and curated supplements into one evidence-based AI briefing. Also supports explicit single-source requests and an independent daily learning exercise.
---

# AI Daily Radar

Read [AGENTS.md](AGENTS.md) and [manifest.yaml](manifest.yaml) at one revision. Load the selected prompt in full.

- Default to [combined-daily](prompts/combined-daily.zh-CN.md). Follow the manifest for both primary protocols, the supplementary registry, verification policy, selection review and daily observation guidance. Do not dispatch two tasks or print two reports.
- For explicit single-source requests, choose [follow-builders-daily](prompts/follow-builders-daily.zh-CN.md) or [aihot-daily](prompts/aihot-daily.zh-CN.md).
- For a learning exercise, use [daily-learning](prompts/daily-learning.zh-CN.md) independently. Do not require the news feed or share learning records.

Only return the requested result in chat. Do not create a schedule or write to a research repository during a run.
