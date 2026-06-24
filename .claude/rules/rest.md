---
paths:
  - "app/**/router.py"
  - "app/main.py"
---
# REST layer conventions

- Endpoints live in `app/<feature>/router.py`; register the router in `app/main.py`.
- Keep controllers thin — delegate all logic to the service layer.
