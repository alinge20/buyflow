from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.infra.repositories.category_repository import CategoryRepository
from app.infra.repositories.product_repository import ProductRepository
from app.infra.repositories.store_repository import StoreRepository
from app.schemas.product import Category, Product, Store
from decimal import Decimal

router = APIRouter(tags=["catalog"])
store_repository = StoreRepository()
category_repository = CategoryRepository()
product_repository = ProductRepository()


@router.get("/tiendas", response_model=list[Store])
def list_stores(db: Session = Depends(get_db)):
    return store_repository.list(db)


@router.get("/categorias", response_model=list[Category])
def list_categories(db: Session = Depends(get_db)):
    return category_repository.list(db)


@router.get("/productos", response_model=list[Product])
def list_products(
    db: Session = Depends(get_db),
    store_id: int | None = Query(None),
    category_id: int | None = Query(None),
    price_min: float | None = Query(None),
    price_max: float | None = Query(None),
    search: str | None = Query(None),
):
    price_min_decimal = Decimal(str(price_min)) if price_min is not None else None
    price_max_decimal = Decimal(str(price_max)) if price_max is not None else None

    products = product_repository.list_filtered(
        db,
        store_id=store_id,
        category_id=category_id,
        price_min=price_min_decimal,
        price_max=price_max_decimal,
        search=search,
    )
    return products


@router.get("/productos/{product_id}", response_model=Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = product_repository.get(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
