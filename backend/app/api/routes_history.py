from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.infra.repositories.favorite_repository import FavoriteRepository
from app.infra.repositories.product_repository import ProductRepository
from app.infra.repositories.view_repository import ViewRepository
from app.schemas.history import Favorite, Viewed

router = APIRouter(tags=["historial"])
favorite_repository = FavoriteRepository()
view_repository = ViewRepository()
product_repository = ProductRepository()


@router.get("/favoritos", response_model=list[Favorite])
def list_favorites(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return favorite_repository.list_by_user(db, current_user.id)


@router.post("/favoritos/{product_id}", response_model=Favorite)
def add_favorite(product_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    product = product_repository.get(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return favorite_repository.add(db, current_user.id, product_id)


@router.delete("/favoritos/{product_id}", status_code=204)
def remove_favorite(product_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)) -> None:
    favorite_repository.remove(db, current_user.id, product_id)


@router.get("/vistos", response_model=list[Viewed])
def list_viewed(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return view_repository.list_by_user(db, current_user.id)
