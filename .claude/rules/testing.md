---
paths:
  - "tests/**/*.py"
---
# Testing conventions

- Integration tests drive the API end-to-end via the FastAPI TestClient
  (see `tests/test_product_integration.py`).
- Write one test per acceptance criterion.
- Register new feature models in `tests/conftest.py` so their tables are created.
