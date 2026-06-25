# inventory-service — working agreement for Claude

A layered **FastAPI** service. When implementing features, follow these rules and
conventions strictly.

## Architecture (layers)

```
REST router  ->  Service (business rules)  ->  Repository (DB access)  ->  ORM model
```

Per feature, files live under `app/<feature>/`:

| Layer | File(s) |
|-------|---------|
| ORM model (entity) | `app/<feature>/models.py` |
| DTOs (request/response) | `app/<feature>/schemas.py` |
| Repository (DB access) | `app/<feature>/repository.py` |
| Service (business rules) | `app/<feature>/service.py` |
| REST (endpoints) | `app/<feature>/router.py` + registered in `app/main.py` |
| Integration tests | `tests/test_<feature>_integration.py` |

The **`product` feature (`app/product/`) is the existing, fully-implemented example.**
Mirror its structure, naming, and style for every new feature.

## Golden rules for implementation

1. **Stay inside the current command's scope.** Implement only the layer/files the
   command and `features/<feature>/plan.md` ask for. Never expand to other layers on
   your own.
2. **After finishing, STOP for review.** Show a short summary + the diff, tick the
   matching checkboxes in `features/<feature>/plan.md`, then wait. Do not continue to
   the next step.
3. **`features/<feature>/plan.md` is the single source of truth** for implementation.
   Work only from it.

`features/<feature>/story.md` is just a backlog user story. It is read **only by
`/plan-feature`** to create `features/<feature>/plan.md`, and is **not** used during
implementation.

## Conventions (cross-cutting)

- Raise domain errors `ResourceNotFoundError` (→ 404) or `BusinessRuleError` (→ 400)
  from `app/common/exceptions.py`.
- Use snake_case for fields and JSON.
- Run tests with `.venv/bin/python -m pytest -q`.

Layer-specific conventions live in `.claude/rules/` and **auto-apply** when that layer's
files are edited (see `.claude/rules/<layer>.md`). New lessons learned from review are
added there via `/capture-learning`.
