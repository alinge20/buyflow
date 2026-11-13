from decimal import Decimal

from pydantic import BaseModel


class Plan(BaseModel):
    id: int
    name: str
    price: Decimal
    description: str | None
    enabled: bool

    class Config:
        from_attributes = True
