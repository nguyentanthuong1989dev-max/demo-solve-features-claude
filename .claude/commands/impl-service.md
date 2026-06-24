---
description: Implement ONLY the service layer (business rules) for a feature
argument-hint: <feature-name>
---
Read the "Service" section of `features/$1/plan.md`.

Implement ONLY the service layer for feature "$1":
- `app/$1/schemas.py` — request/response DTOs (mirror `app/product/schemas.py`)
- `app/$1/service.py` — business rules (mirror `app/product/service.py`)

Enforce the business rules from the Service section of `features/$1/plan.md` here, raising
`ResourceNotFoundError` or `BusinessRuleError` as appropriate. If the feature depends on products, REUSE the
existing product repository/model — do not duplicate product logic.

Do NOT touch the router, `app/main.py`, or tests.
Follow `CLAUDE.md` conventions.

When done: show the diff, tick the Service checkboxes in `features/$1/plan.md`, give a short
summary, and STOP for review.
