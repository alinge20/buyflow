from __future__ import annotations

from sqlalchemy.orm import Session, selectinload

from app.domain.models.tables import FavoriteProduct
from .base import SQLAlchemyRepository


class FavoriteRepository(SQLAlchemyRepository[FavoriteProduct]):
    def __init__(self) -> None:
        super().__init__(FavoriteProduct)

    def list_by_user(self, session: Session, user_id: int):
        return (
            session.query(FavoriteProduct)
            .options(selectinload(FavoriteProduct.product))
            .filter(FavoriteProduct.user_id == user_id)
            .all()
        )

    def add(self, session: Session, user_id: int, product_id: int) -> FavoriteProduct:
        favorite = FavoriteProduct(user_id=user_id, product_id=product_id)
        session.add(favorite)
        session.flush()
        return (
            session.query(FavoriteProduct)
            .options(selectinload(FavoriteProduct.product))
            .filter(FavoriteProduct.id == favorite.id)
            .one()
        )

    def remove(self, session: Session, user_id: int, product_id: int) -> None:
        session.query(FavoriteProduct).filter(
            FavoriteProduct.user_id == user_id, FavoriteProduct.product_id == product_id
        ).delete()
