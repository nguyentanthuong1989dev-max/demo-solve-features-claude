---
description: Implement the integration tests (LAST layer) for a feature
argument-hint: <feature-name>
---
Read the "Integration tests" section of `features/$1/plan.md`.

Implement ONLY the integration tests for feature "$1":
- `tests/test_$1_integration.py` — drive the API end-to-end, one test per acceptance
  criterion (mirror `tests/test_product_integration.py`)

Then run them: `.venv/bin/python -m pytest -q`

Show the results, tick the test checkboxes in `features/$1/plan.md`, give a short summary, and STOP
for review.
