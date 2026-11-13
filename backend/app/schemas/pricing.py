from __future__ import annotations

from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class CommissionRuleBase(BaseModel):
    store_id: Optional[int]
    category_id: Optional[int]
    percentage: Optional[Decimal]
    fixed_amount: Optional[Decimal]
    epsilon: Decimal = Decimal("0.00")


class CommissionRule(CommissionRuleBase):
    id: int

    class Config:
        from_attributes = True


class CommissionRuleCreate(CommissionRuleBase):
    pass
