"""REST layer: HTTP endpoints for products."""
from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.product.repository import ProductRepository
from app.product.schemas import AdjustStockRequest, CreateProductRequest, ProductResponse
from app.product.service import ProductService

router = APIRouter(prefix="/api/products", tags=["products"])


def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))


@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    request: CreateProductRequest,
    service: ProductService = Depends(get_product_service),
):
    return ProductResponse.model_validate(service.create(request))


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    service: ProductService = Depends(get_product_service),
):
    return ProductResponse.model_validate(service.get_by_id(product_id))


@router.get("", response_model=List[ProductResponse])
def list_products(service: ProductService = Depends(get_product_service)):
    return [ProductResponse.model_validate(p) for p in service.list()]


@router.post("/{product_id}/stock-adjustments", response_model=ProductResponse)
def adjust_stock(
    product_id: int,
    request: AdjustStockRequest,
    service: ProductService = Depends(get_product_service),
):
    return ProductResponse.model_validate(service.adjust_stock(product_id, request.delta))
