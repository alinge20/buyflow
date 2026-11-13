from __future__ import annotations

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel

from app.schemas.product import Product


class CartItem(BaseModel):
    id: int
    product: Product
    quantity: int

    class Config:
        from_attributes = True


class CartUpdate(BaseModel):
    product_id: int
    quantity: int


class CheckoutRequest(BaseModel):
    payment_method_id: int
    shipping_address: str


class CheckoutResponse(BaseModel):
    order_id: int
    provider_reference: str
