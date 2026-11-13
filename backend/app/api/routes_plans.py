from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.infra.repositories.plan_repository import PlanRepository
from app.schemas.plan import Plan

router = APIRouter(prefix="/planes", tags=["planes"])
plan_repository = PlanRepository()


@router.get("", response_model=list[Plan])
def list_plans(db: Session = Depends(get_db)):
    return plan_repository.list(db)
