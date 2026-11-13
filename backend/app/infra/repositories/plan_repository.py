from __future__ import annotations

from app.domain.models.tables import Plan
from .base import SQLAlchemyRepository


class PlanRepository(SQLAlchemyRepository[Plan]):
    def __init__(self) -> None:
        super().__init__(Plan)
