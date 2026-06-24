---
description: Implement ONLY the REST layer for a feature
argument-hint: <feature-name>
---
Read the "REST" section of `features/$1/plan.md`.

Implement ONLY the REST layer for feature "$1":
- `app/$1/router.py` — the endpoints (mirror `app/product/router.py`)
- register the router in `app/main.py` (`include_router`)

Do NOT implement integration tests yet. Do NOT change service or repository logic.
Follow `CLAUDE.md` conventions.

When done: show the diff, tick the REST checkboxes in `features/$1/plan.md`, give a short summary,
and STOP for review.
