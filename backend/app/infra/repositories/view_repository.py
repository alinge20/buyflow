from __future__ import annotations

from sqlalchemy.orm import Session, selectinload

from app.domain.models.tables import ViewedProduct
from .base import SQLAlchemyRepository


class ViewRepository(SQLAlchemyRepository[ViewedProduct]):
    def __init__(self) -> None:
        super().__init__(ViewedProduct)

    def list_by_user(self, session: Session, user_id: int):
        return (
            session.query(ViewedProduct)
            .options(selectinload(ViewedProduct.product))
            .filter(ViewedProduct.user_id == user_id)
            .all()
        )

    def record(self, session: Session, user_id: int, product_id: int) -> ViewedProduct:
        view = ViewedProduct(user_id=user_id, product_id=product_id)
        session.add(view)
        session.flush()
        return (
            session.query(ViewedProduct)
            .options(selectinload(ViewedProduct.product))
            .filter(ViewedProduct.id == view.id)
            .one()
        )
