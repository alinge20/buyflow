from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy.orm import Session

from app.domain.models.tables import CommissionRule
from .base import SQLAlchemyRepository


class CommissionRuleRepository(SQLAlchemyRepository[CommissionRule]):
    def __init__(self) -> None:
        super().__init__(CommissionRule)

    def find_applicable(
        self,
        session: Session,
        store_id: Optional[int],
        category_id: Optional[int],
    ) -> Optional[CommissionRule]:
        query = session.query(CommissionRule)
        if store_id:
            query = query.filter(CommissionRule.store_id == store_id)
        if category_id:
            query = query.filter(CommissionRule.category_id == category_id)
        return query.first()
