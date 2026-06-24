"""Service layer: business rules live here, not in the controller or repository."""
from typing import List

from app.common.exceptions import BusinessRuleError, ResourceNotFoundError
from app.product.models import Product
from app.product.repository import ProductRepository
from app.product.schemas import CreateProductRequest


class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def create(self, request: CreateProductRequest) -> Product:
        if self.repository.exists_by_sku(request.sku):
            raise BusinessRuleError(f"SKU already exists: {request.sku}")
        product = Product(
            sku=request.sku,
            name=request.name,
            price=request.price,
            stock_quantity=request.stock_quantity,
        )
        return self.repository.save(product)

    def get_by_id(self, product_id: int) -> Product:
        product = self.repository.get(product_id)
        if product is None:
            raise ResourceNotFoundError(f"Product not found: {product_id}")
        return product

    def list(self) -> List[Product]:
        return self.repository.list()

    def adjust_stock(self, product_id: int, delta: int) -> Product:
        product = self.get_by_id(product_id)
        new_quantity = product.stock_quantity + delta
        if new_quantity < 0:
            raise BusinessRuleError(
                f"Stock cannot go negative. Current: {product.stock_quantity}, delta: {delta}"
            )
        product.stock_quantity = new_quantity
        return self.repository.save(product)
