---
paths:
  - "app/**/repository.py"
  - "app/**/models.py"
---
# Repository / data layer conventions

- DB access goes through a repository class; services never touch the DB session directly.
- Mirror the structure of `app/product/repository.py` and `app/product/models.py`.
