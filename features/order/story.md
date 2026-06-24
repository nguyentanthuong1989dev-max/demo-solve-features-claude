# Feature: Place an Order

> Status: **Not implemented** — this is the target feature for the segmented
> layer-by-layer workflow experiment. See `../../../../docs/problem-1-solution-plan.md`.

## User story

**As** a sales operator
**I want** to place an order for a product
**So that** the product's stock is reduced and the order is recorded.

## Acceptance criteria

### AC1 — Place an order (happy path)
- **Given** a product exists with enough stock
- **When** I `POST /api/orders` with `{ "product_id": 1, "quantity": 3 }`
- **Then** the order is created (HTTP 201)
- **And** the product's stock is decremented by the ordered quantity
- **And** the response includes the order id, product_id, quantity, unit price (at
  time of order) and total.

### AC2 — Product must exist
- **Given** no product with the given id
- **When** I place an order for it
- **Then** the response is HTTP 404.

### AC3 — Quantity must be positive
- **Given** any product
- **When** I place an order with `quantity <= 0`
- **Then** the response is HTTP 400.

### AC4 — Not enough stock
- **Given** a product whose stock is less than the requested quantity
- **When** I place the order
- **Then** the response is HTTP 400
- **And** the product's stock is unchanged.

### AC5 — Fetch an order
- **Given** an order exists
- **When** I `GET /api/orders/{id}`
- **Then** I get the order (HTTP 200), or HTTP 404 if it does not exist.

## API

| Method | Endpoint | Body | Success |
|--------|----------|------|---------|
| `POST` | `/api/orders` | `{ "product_id": int, "quantity": int }` | 201 + order |
| `GET`  | `/api/orders/{id}` | — | 200 + order |

## Notes / scope

- Business rules (must-exist, quantity > 0, enough stock, stock decrement) live in
  the **service layer**, mirroring how `ProductService` works.
- Persist `product_id`, `quantity`, `unit_price` (copied from the product at order
  time), and `total` (`unit_price * quantity`).
- Reuse the existing `Product` model/repository; do not duplicate product logic.
- Out of scope: cancelling orders, multi-line orders, payments.

## Why this feature for the experiment

It touches **all four layers** (repository → service → rest → integration test),
**depends on the existing `Product` code**, and has **real business rules** — so it
exercises every per-layer command in the workflow rather than trivial CRUD.
