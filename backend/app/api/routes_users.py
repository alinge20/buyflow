from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user, require_role
from app.infra.repositories.user_repository import UserRepository
from app.schemas.auth import UserPublic

router = APIRouter(prefix="/usuarios", tags=["usuarios"])
repository = UserRepository()


@router.get("", response_model=list[UserPublic])
def list_users(
    db: Session = Depends(get_db),
    _: None = Depends(require_role("admin")),
):
    users = repository.list(db)
    return users


@router.get("/me", response_model=UserPublic)
def get_me(current_user=Depends(get_current_user)):
    return current_user
