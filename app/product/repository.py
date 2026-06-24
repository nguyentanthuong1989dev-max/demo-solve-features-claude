"""Repository layer: all DB access for products goes through here."""
from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.product.models import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, product_id: int) -> Optional[Product]:
        return self.db.get(Product, product_id)

    def find_by_sku(self, sku: str) -> Optional[Product]:
        return self.db.execute(
            select(Product).where(Product.sku == sku)
        ).scalar_one_or_none()

    def exists_by_sku(self, sku: str) -> bool:
        return self.find_by_sku(sku) is not None

    def list(self) -> List[Product]:
        return list(self.db.execute(select(Product)).scalars().all())

    def save(self, product: Product) -> Product:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
