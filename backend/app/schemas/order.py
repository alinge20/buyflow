from datetime import datetime
from decimal import Decimal
from typing import List

from pydantic import BaseModel

from app.schemas.product import Product


class OrderDetail(BaseModel):
    product: Product
    quantity: int
    unit_price: Decimal
    commission_unit: Decimal

    class Config:
        from_attributes = True


class Order(BaseModel):
    id: int
    status: str
    created_at: datetime
    delivered_at: datetime | None
    shipping_address: str
    details: List[OrderDetail]

    class Config:
        from_attributes = True
