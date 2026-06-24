# inventory-service (demo)

A small but realistic **FastAPI** service used to experiment with the
**segmented, layer-by-layer AI workflow** (see `../../docs/problem-1-solution-plan.md`).

It keeps the same **layered architecture** the team uses on real projects, so the
workflow we practice here transfers directly:

- **Python 3.9+ / FastAPI / SQLAlchemy 2 / Pydantic 2**
- Layers: **REST router → Service (business rules) → Repository (DB access) → model**
- **SQLite** for local runs and tests (no Docker needed)
- **pytest** integration tests that drive the real API end-to-end

---

## Architecture / layers

```
app/
├── main.py                 # FastAPI app + exception handlers (wiring)
├── database.py             # engine, session, Base, get_db dependency
├── common/
│   └── exceptions.py       # ResourceNotFoundError (404), BusinessRuleError (400)
└── product/                # REFERENCE FEATURE (fully implemented)
    ├── router.py           # REST layer
    ├── service.py          # Service layer (business rules)
    ├── repository.py       # Repository layer (DB access)
    ├── models.py           # ORM entity
    └── schemas.py          # Pydantic DTOs

tests/
├── conftest.py             # TestClient + in-memory SQLite
└── test_product_integration.py
```

The `product` package is a **complete reference feature** — use it as the pattern the
AI should imitate when building new features.

---

## Reference feature: Product

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/products` | Create a product (rule: SKU must be unique) |
| `GET`  | `/api/products/{id}` | Fetch one product (404 if missing) |
| `GET`  | `/api/products` | List all products |
| `POST` | `/api/products/{id}/stock-adjustments` | Adjust stock by a delta (rule: stock can't go negative) |

Business rules live in `ProductService` — not in the router or repository.

---

## Setup

```bash
cd demo/inventory-service
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run it

```bash
uvicorn app.main:app --reload
# API docs at http://localhost:8000/docs
```

Quick smoke test:

```bash
curl -s -X POST localhost:8000/api/products \
  -H 'Content-Type: application/json' \
  -d '{"sku":"SKU-1","name":"Widget","price":"9.99","stock_quantity":10}'

curl -s localhost:8000/api/products/1
```

## Test it

```bash
pytest -q        # no Docker needed; uses in-memory SQLite
```

---

## Planned features

Feature specs / user stories live in [`features/`](./features):

- [`features/order/story.md`](./features/order/story.md) — **Place an Order** (not yet
  implemented; the target for the layer-by-layer workflow experiment). Its generated
  plan lives alongside it at `features/order/plan.md`.
