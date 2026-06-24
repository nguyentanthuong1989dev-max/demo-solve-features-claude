---
description: Turn a feature spec into a layered plan.md (planning only, no code)
argument-hint: <feature-name>
---
Read the feature spec in `features/$1/story.md` and the conventions in `CLAUDE.md`.

Produce a file `features/$1/plan.md` for feature "$1" that breaks the work into the four layers,
in build order, each with a short checklist of concrete, checkable steps:

1. **Repository** — `app/$1/models.py` (ORM entity), `app/$1/repository.py`
2. **Service** — `app/$1/schemas.py` (DTOs), `app/$1/service.py` (business rules)
3. **REST** — `app/$1/router.py`, wire it into `app/main.py`
4. **Integration tests** — `tests/test_$1_integration.py` (LAST)

Base the steps on the acceptance criteria in the spec, and mirror the existing
`product` feature's structure.

Do NOT write any implementation code. Only create/update `features/$1/plan.md`.
When done, show `features/$1/plan.md` and STOP for review.
