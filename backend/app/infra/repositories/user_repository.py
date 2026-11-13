from __future__ import annotations

from typing import Optional

from sqlalchemy.orm import Session

from app.domain.models.tables import User
from .base import SQLAlchemyRepository


class UserRepository(SQLAlchemyRepository[User]):
    def __init__(self) -> None:
        super().__init__(User)

    def get_by_email(self, session: Session, email: str) -> Optional[User]:
        return session.query(User).filter(User.email == email).one_or_none()
