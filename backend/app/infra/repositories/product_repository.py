from __future__ import annotations

from decimal import Decimal
from typing import List, Optional, Sequence

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.domain.models.tables import Product, ProductCategoryAssociation
from .base import SQLAlchemyRepository


class ProductRepository(SQLAlchemyRepository[Product]):
    def __init__(self) -> None:
        super().__init__(Product)

    def list_filtered(
        self,
        session: Session,
        store_id: Optional[int] = None,
        category_id: Optional[int] = None,
        price_min: Optional[Decimal] = None,
        price_max: Optional[Decimal] = None,
        search: Optional[str] = None,
    ) -> Sequence[Product]:
        query = session.query(Product)

        if store_id:
            query = query.filter(Product.store_id == store_id)
        if category_id:
            query = query.join(ProductCategoryAssociation).filter(
                ProductCategoryAssociation.category_id == category_id
            )
        if price_min is not None:
            query = query.filter(Product.price >= price_min)
        if price_max is not None:
            query = query.filter(Product.price <= price_max)
        if search:
            like_expr = f"%{search.lower()}%"
            query = query.filter(or_(Product.name.ilike(like_expr), Product.description.ilike(like_expr)))

        return query.all()
