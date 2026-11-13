from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_role
from app.infra.repositories.commission_rule_repository import CommissionRuleRepository
from app.schemas.pricing import CommissionRule, CommissionRuleCreate

router = APIRouter(prefix="/pricing", tags=["pricing"])
repository = CommissionRuleRepository()


@router.get("/commission-rules", response_model=list[CommissionRule])
def list_commission_rules(db: Session = Depends(get_db), _: None = Depends(require_role("admin"))):
    return repository.list(db)


@router.post("/commission-rules", response_model=CommissionRule)
def create_commission_rule(
    payload: CommissionRuleCreate,
    db: Session = Depends(get_db),
    _: None = Depends(require_role("admin")),
):
    rule = repository.create(
        db,
        store_id=payload.store_id,
        category_id=payload.category_id,
        percentage=payload.percentage,
        fixed_amount=payload.fixed_amount,
        epsilon=payload.epsilon,
    )
    return rule
