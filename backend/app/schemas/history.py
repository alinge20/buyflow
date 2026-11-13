from datetime import datetime

from pydantic import BaseModel

from app.schemas.product import Product


class Favorite(BaseModel):
    id: int
    product: Product
    added_at: datetime

    class Config:
        from_attributes = True


class Viewed(BaseModel):
    id: int
    product: Product
    viewed_at: datetime

    class Config:
        from_attributes = True
