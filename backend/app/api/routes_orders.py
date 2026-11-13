from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.infra.repositories.order_repository import OrderRepository
from app.services.integrations.adapters_registry import get_adapter
from app.schemas.order import Order

router = APIRouter(prefix="/pedidos", tags=["pedidos"])
order_repository = OrderRepository()


@router.get("", response_model=list[Order])
def list_orders(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return order_repository.list_by_user(db, current_user.id)


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    order = order_repository.get_with_details(db, order_id)
    if not order or order.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.get("/{order_id}/track")
async def track_order(order_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    order = order_repository.get_with_details(db, order_id)
    if not order or order.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Order not found")
    adapter = get_adapter(order.payment_method.method_type if order.payment_method else "amazon")
    return await adapter.track_order(f"ORDER-{order.id}")
