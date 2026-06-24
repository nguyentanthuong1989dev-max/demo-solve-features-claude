---
description: Implement ONLY the repository/data layer for a feature
argument-hint: <feature-name>
---
Read the "Repository" section of `features/$1/plan.md`.

Implement ONLY the data layer for feature "$1":
- `app/$1/models.py` — the ORM entity (mirror `app/product/models.py`)
- `app/$1/repository.py` — the repository class (mirror `app/product/repository.py`)

Do NOT touch the service, schemas, router, `app/main.py`, or tests.
Follow `CLAUDE.md` conventions.

When done: show the diff, tick the Repository checkboxes in `features/$1/plan.md`, give a short
summary, and STOP for review.
