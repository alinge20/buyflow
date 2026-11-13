from __future__ import annotations

from sqlalchemy.orm import Session

from app.domain.models.tables import SearchHistory
from .base import SQLAlchemyRepository


class SearchRepository(SQLAlchemyRepository[SearchHistory]):
    def __init__(self) -> None:
        super().__init__(SearchHistory)

    def list_by_user(self, session: Session, user_id: int):
        return session.query(SearchHistory).filter(SearchHistory.user_id == user_id).all()

    def record(self, session: Session, user_id: int, term: str, results: int) -> SearchHistory:
        search = SearchHistory(user_id=user_id, term=term, results_found=results)
        session.add(search)
        session.flush()
        return search
