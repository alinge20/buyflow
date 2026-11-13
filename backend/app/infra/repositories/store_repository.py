from __future__ import annotations

from app.domain.models.tables import Store
from .base import SQLAlchemyRepository


class StoreRepository(SQLAlchemyRepository[Store]):
    def __init__(self) -> None:
        super().__init__(Store)
