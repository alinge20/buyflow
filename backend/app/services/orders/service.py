from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Iterable

from sqlalchemy.orm import Session

from app.domain.models.tables import Cart, Order
from app.infra.repositories.cart_repository import CartRepository
from app.infra.repositories.order_repository import OrderRepository
from app.core.events import event_bus
from app.services.integrations.adapters_registry import get_adapter
from app.services.pricing.engine import pricing_engine

cart_repository = CartRepository()
order_repository = OrderRepository()


@dataclass
class CheckoutResult:
    order: Order
    provider_reference: str


async def checkout(
    *,
    session: Session,
    user_id: int,
    payment_method_id: int,
    shipping_address: str,
) -> CheckoutResult:
    cart_items = cart_repository.list_by_user(session, user_id)
    if not cart_items:
        raise ValueError("Cart is empty")

    details_payload: list[dict] = []
    competitor_prices = [item.product.price for item in cart_items]

    total = Decimal("0.00")
    for item in cart_items:
        category_id = item.product.categories[0].id if item.product.categories else None
        final_price = pricing_engine.compute_final_price(
            session=session,
            base_price=Decimal(item.product.price),
            competitor_prices=competitor_prices,
            store_id=item.product.store_id,
            category_id=category_id,
        )
        commission_unit = final_price - Decimal(item.product.price)
        details_payload.append(
            {
                "product_id": item.product_id,
                "quantity": item.quantity,
                "unit_price": final_price,
                "commission_unit": commission_unit,
            }
        )
        total += final_price * item.quantity

    order = order_repository.create_with_details(
        session,
        user_id=user_id,
        payment_method_id=payment_method_id,
        status="pendiente",
        shipping_address=shipping_address,
        details=details_payload,
    )

    adapter = get_adapter(order.payment_method.method_type if order.payment_method else "amazon")
    provider_response = await adapter.place_order({"order_id": order.id, "total": str(total)})

    session.query(Cart).filter(Cart.user_id == user_id).delete()
    await event_bus.publish(
        "order.created",
        {
            "order_id": order.id,
            "user_id": user_id,
            "total": str(total),
            "provider_reference": provider_response.get("reference"),
        },
    )

    return CheckoutResult(order=order, provider_reference=provider_response.get("reference", ""))
