# inventory-service

A small **FastAPI** service for managing product inventory and orders.

Built with a clean **layered architecture**:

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
└── product/                # product feature
    ├── router.py           # REST layer
    ├── service.py          # Service layer (business rules)
    ├── repository.py       # Repository layer (DB access)
    ├── models.py           # ORM entity
    └── schemas.py          # Pydantic DTOs

tests/
├── conftest.py             # TestClient + in-memory SQLite
└── test_product_integration.py
```

The `product` package is a complete, working feature implemented across all layers.

---

## Product feature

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
cd inventory-service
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
  implemented).

## How to use
```viet
Vấn đề 1: enhance AI development workflow
Hiện tại bên bạn đang dùng một file plan.md để init những gì cần cho một feature, rồi để agent dựa vào đó develop. Cách này khá ổn với task hoặc feature nhỏ, nhưng với feature lớn thì mọi thứ dễ bị lạc, agent có thể làm không sát ý. Với case này, mình muốn propose là một AI workflow để chia nhỏ công việc rõ ràng hơn, đồng thời có human-in-the-loop để review ở từng bước.
Dựa trên flow bạn mô tả, mình dựng một codebase đơn giản để demo, bạn rảnh thì có thể thử. Ý tưởng như này:
Mình tạo một folder features, bên trong có các subfolder đại diện cho từng feature đang làm. Trong demo, mỗi feature có file story.md, chính là user story lấy từ backlog.
Về phần AI: vì bên bạn dùng Claude, nên mình tạo file CLAUDE.md (như bạn biết, đây là file đầu tiên Claude agent đọc, chứa context repo, rule chung, v.v.).
Để giải quyết việc chia nhỏ task, mình dùng concept command. Mình tạo sẵn 5 command trong .claude/commands, tương ứng đúng với 5 bước trong workflow của bạn.
Cách dùng:
Chạy /plan-feature <tên_feature> → command này sẽ đọc user story + CLAUDE.md + các context liên quan để generate ra plan.md (gồm các step cần làm). Bạn review xong thì nó lưu plan vào đúng subfolder của feature đó.
Sau đó agent sẽ suggest bước tiếp theo (đã define sẵn trong command). Bạn chỉ cần chạy command đó → agent làm đúng step đó, xin bạn review, đồng thời tick done vào plan.md. Đây sẽ là source of truth duy nhất mà nó bám vào.
Tiếp tục như vậy cho tới khi hoàn thành feature.
Đây chỉ là bộ khung ban đầu, bạn hoàn toàn có thể enhance thêm nhiều thứ: chỉnh lại từng command, nhét sub-agent vào từng command (ví dụ agent chuyên implement, agent self-review để compare code với plan...), hoặc thêm skill để chuyên biệt hơn. Mỗi cái đều cần test và thử nghiệm dần, không thể tối ưu ngay từ lần đầu .
Vấn đề 2: cơ chế để nó giỏi dần theo thời gian
Bạn có nói là muốn có một cơ chế để hệ thống ngày càng tốt hơn theo thời gian, dựa trên review của senior và kinh nghiệm tích lũy.
Mình nghĩ có thể dùng .claude/rules. Cái này khác với rule trong CLAUDE.md:
CLAUDE.md thì luôn luôn được load.
Còn file trong rules chỉ được load khi file liên quan được touch.
```
