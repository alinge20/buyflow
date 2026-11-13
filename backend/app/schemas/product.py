from __future__ import annotations

from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel


class Category(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        from_attributes = True


class Store(BaseModel):
    id: int
    name: str
    api_url: Optional[str]
    country: Optional[str]

    class Config:
        from_attributes = True


class Product(BaseModel):
    id: int
    name: str
    brand: Optional[str]
    description: Optional[str]
    price: Decimal
    specifications: Optional[str]
    image_url: Optional[str]
    available: bool
    store: Optional[Store]
    categories: List[Category] = []

    class Config:
        from_attributes = True


class ProductCreate(BaseModel):
    name: str
    brand: Optional[str]
    description: Optional[str]
    price: Decimal
    specifications: Optional[str]
    image_url: Optional[str]
    available: bool = True
    store_id: int
    category_ids: List[int] = []


class ProductFilter(BaseModel):
    store_id: Optional[int]
    category_id: Optional[int]
    price_min: Optional[Decimal]
    price_max: Optional[Decimal]
    search: Optional[str]
