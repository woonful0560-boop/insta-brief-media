# @lazyops.ai_ weekly run (Fri 21:17 KST)

Goal: growth (saves + reach) and lead capture (comment STACK → cheat sheet → newsletter/template/affiliate).

| Step | What | Tool |
|---|---|---|
| 1. Feedback | Pull last 7 days of lazyops posts: reach, saves, comments, shares. Metricool first (brand with Instagram `lazyops.ai_`); if not connected, Buffer `list_posts` status sent + `includeMetrics`. Normalize → `metrics.json`. | `insights.py metrics.json lazyops/<week>/` → `insights.md` |
| 2. Plan | 2 reels + 2 carousels (`strategy.FORMAT_MIX`). Hooks follow `strategy.HOOK_BRIEF`: concrete time/cost/step savings for US solo founders. Carousel A = STACK (tools + costs), Carousel B = FLOW (step-by-step). Apply the "Copy next week" lines from `insights.md`. | overwrite `content.py` |
| 3. Build | Render + package + cheat sheet. Review frames/slides. | `render.py OUT`, `docs.py OUT` |
| 4. Slot guard | Dump Buffer `list_posts` (org, status scheduled) and (lazyops channel, target week, any status) to JSON. Schedule ONLY the `schedule` list; record `defer` in `lazyops/<week>/slot_plan.json`. | `buffer_slots.py` |
| 5. Schedule | `create_post` once per slot in `schedule`. | Buffer |
| 6. Report | Korean, 5–8 lines: scheduled / deferred, Buffer used/remaining, what last week's data changed. | |

Tue 21:17 KST top-up run: read the latest `slot_plan.json`, re-run `buffer_slots.py`, schedule deferred items whose slot is still in the future. Nothing else.

Rules
- One comment keyword: **STACK** (`strategy.CTA_KEYWORD`). Still answer legacy SYSTEM/FLOW comments from week 1.
- Never exceed `BUFFER_ORG_LIMIT − RESERVE_FOR_OTHERS` (10 − 2) for the org; never create a post twice.
- Links: fill `strategy.LINKS` (newsletter, template, affiliate URLs) then `python docs.py --site-only`. Unset links fall back to official URLs or hide the button.
