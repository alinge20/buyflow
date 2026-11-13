from __future__ import annotations

from sqlalchemy.orm import Session

from app.domain.models.tables import PaymentMethod
from .base import SQLAlchemyRepository


class PaymentRepository(SQLAlchemyRepository[PaymentMethod]):
    def __init__(self) -> None:
        super().__init__(PaymentMethod)

    def list(self, session: Session):
        return super().list(session)
