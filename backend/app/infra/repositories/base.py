from __future__ import annotations

from typing import Generic, Iterable, List, Optional, Sequence, Type, TypeVar

from sqlalchemy.orm import Session

from app.domain.models.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class SQLAlchemyRepository(Generic[ModelType]):
    def __init__(self, model: Type[ModelType]) -> None:
        self.model = model

    def get(self, session: Session, entity_id: int) -> Optional[ModelType]:
        return session.get(self.model, entity_id)

    def list(self, session: Session) -> Sequence[ModelType]:
        return session.query(self.model).all()

    def create(self, session: Session, **kwargs) -> ModelType:
        entity = self.model(**kwargs)
        session.add(entity)
        session.flush()
        return entity

    def delete(self, session: Session, entity_id: int) -> None:
        entity = self.get(session, entity_id)
        if entity:
            session.delete(entity)
