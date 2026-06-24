"""Pydantic DTOs (request/response models)."""
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class CreateProductRequest(BaseModel):
    sku: str = Field(min_length=1)
    name: str = Field(min_length=1)
    price: Decimal = Field(ge=0)
    stock_quantity: int = Field(ge=0)


class AdjustStockRequest(BaseModel):
    # Positive delta adds stock; negative delta removes it.
    delta: int


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sku: str
    name: str
    price: Decimal
    stock_quantity: int
