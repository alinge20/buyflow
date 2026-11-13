from __future__ import annotations

from typing import Sequence

from sqlalchemy.orm import Session, selectinload

from app.domain.models.tables import Order, OrderDetail
from .base import SQLAlchemyRepository


class OrderRepository(SQLAlchemyRepository[Order]):
    def __init__(self) -> None:
        super().__init__(Order)

    def list_by_user(self, session: Session, user_id: int) -> Sequence[Order]:
        return (
            session.query(Order)
            .options(
                selectinload(Order.details).selectinload(OrderDetail.product),
                selectinload(Order.payment_method),
            )
            .filter(Order.user_id == user_id)
            .all()
        )

    def get_with_details(self, session: Session, order_id: int) -> Order | None:
        return (
            session.query(Order)
            .options(
                selectinload(Order.details).selectinload(OrderDetail.product),
                selectinload(Order.payment_method),
            )
            .filter(Order.id == order_id)
            .one_or_none()
        )

    def create_with_details(
        self,
        session: Session,
        *,
        user_id: int,
        payment_method_id: int,
        status: str,
        shipping_address: str,
        details: list[dict],
    ) -> Order:
        order = Order(
            user_id=user_id,
            payment_method_id=payment_method_id,
            status=status,
            shipping_address=shipping_address,
        )
        session.add(order)
        session.flush()
        for detail in details:
            order_detail = OrderDetail(order_id=order.id, **detail)
            session.add(order_detail)
        session.flush()
        session.refresh(order)
        return order
