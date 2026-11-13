from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.integrations.service import import_products

router = APIRouter(prefix="/integraciones", tags=["integraciones"])


@router.post("/{store_name}/import")
async def trigger_import(store_name: str, db: Session = Depends(get_db)):
    try:
        result = await import_products(db, store_name)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return result


@router.post("/{store_name}/webhook")
async def receive_webhook(store_name: str, payload: dict):
    return {"store": store_name, "payload": payload}
