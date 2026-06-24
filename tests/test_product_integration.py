"""Integration tests for the Product feature, driving the API end-to-end."""


def test_create_and_fetch_product(client):
    resp = client.post(
        "/api/products",
        json={"sku": "SKU-1", "name": "Widget", "price": "9.99", "stock_quantity": 10},
    )
    assert resp.status_code == 201
    product_id = resp.json()["id"]

    fetched = client.get(f"/api/products/{product_id}")
    assert fetched.status_code == 200
    assert fetched.json()["sku"] == "SKU-1"
    assert fetched.json()["stock_quantity"] == 10


def test_get_missing_product_returns_404(client):
    resp = client.get("/api/products/999")
    assert resp.status_code == 404


def test_rejects_duplicate_sku(client):
    payload = {"sku": "SKU-DUP", "name": "A", "price": "1.00", "stock_quantity": 1}
    client.post("/api/products", json=payload)

    second = client.post("/api/products", json=payload)
    assert second.status_code == 400


def test_adjust_stock_increases_quantity(client):
    created = client.post(
        "/api/products",
        json={"sku": "SKU-ADD", "name": "C", "price": "1.00", "stock_quantity": 5},
    )
    product_id = created.json()["id"]

    resp = client.post(f"/api/products/{product_id}/stock-adjustments", json={"delta": 3})
    assert resp.status_code == 200
    assert resp.json()["stock_quantity"] == 8


def test_rejects_stock_going_negative(client):
    created = client.post(
        "/api/products",
        json={"sku": "SKU-NEG", "name": "B", "price": "1.00", "stock_quantity": 5},
    )
    product_id = created.json()["id"]

    resp = client.post(f"/api/products/{product_id}/stock-adjustments", json={"delta": -10})
    assert resp.status_code == 400
