from __future__ import annotations

from app.domain.models.tables import ProductCategory
from .base import SQLAlchemyRepository


class CategoryRepository(SQLAlchemyRepository[ProductCategory]):
    def __init__(self) -> None:
        super().__init__(ProductCategory)
