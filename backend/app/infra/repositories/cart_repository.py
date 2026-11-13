from __future__ import annotations

from typing import Sequence

from sqlalchemy.orm import Session, selectinload

from app.domain.models.tables import Cart, Product
from .base import SQLAlchemyRepository


class CartRepository(SQLAlchemyRepository[Cart]):
    def __init__(self) -> None:
        super().__init__(Cart)

    def list_by_user(self, session: Session, user_id: int) -> Sequence[Cart]:
        return (
            session.query(Cart)
            .options(
                selectinload(Cart.product).selectinload(Product.categories)
            )
            .filter(Cart.user_id == user_id)
            .all()
        )

    def upsert(self, session: Session, user_id: int, product_id: int, quantity: int) -> Cart:
        item = (
            session.query(Cart)
            .filter(Cart.user_id == user_id, Cart.product_id == product_id)
            .one_or_none()
        )
        if item:
            item.quantity = quantity
        else:
            item = Cart(user_id=user_id, product_id=product_id, quantity=quantity)
            session.add(item)
        session.flush()
        return (
            session.query(Cart)
            .options(
                selectinload(Cart.product).selectinload(Product.categories)
            )
            .filter(Cart.id == item.id)
            .one()
        )

    def remove(self, session: Session, user_id: int, product_id: int) -> None:
        session.query(Cart).filter(Cart.user_id == user_id, Cart.product_id == product_id).delete()
        session.flush()
