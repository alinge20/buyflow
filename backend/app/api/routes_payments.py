import base64
import os

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.infra.repositories.payment_repository import PaymentRepository
from app.schemas.payment import PaymentMethod, PaymentTokenizeRequest, PaymentTokenizeResponse

router = APIRouter(prefix="/pagos", tags=["pagos"])
payment_repository = PaymentRepository()


@router.get("", response_model=list[PaymentMethod])
def list_payment_methods(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return payment_repository.list(db)


@router.post("", response_model=PaymentTokenizeResponse)
def tokenize_payment_method(
    payload: PaymentTokenizeRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    token = base64.b64encode(os.urandom(16)).decode()
    method = payment_repository.create(
        db,
        method_type=payload.method_type,
        encrypted_data=token,
    )
    return PaymentTokenizeResponse(method_id=method.id, token=token)
