from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.api.deps import get_current_user, get_db
from app.infra.repositories.cart_repository import CartRepository
from app.schemas.cart import CartItem, CartUpdate, CheckoutRequest, CheckoutResponse
from app.domain.models.tables import Product as ProductModel
from app.services.orders.service import checkout

router = APIRouter(prefix="/carrito", tags=["carrito"])
cart_repository = CartRepository()


class AddToCartRequest(BaseModel):
    product_id: int
    quantity: int = 1


@router.get("", response_model=list[CartItem])
def get_cart(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_repository.list_by_user(db, current_user.id)


@router.post("/add", response_model=CartItem)
def add_to_cart(
    item: AddToCartRequest, 
    current_user=Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """Agregar producto al carrito o incrementar cantidad si ya existe"""
    try:
        # Validar que el producto exista
        product = db.query(ProductModel).filter(ProductModel.id == item.product_id).one_or_none()
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")

        existing_items = cart_repository.list_by_user(db, current_user.id)
        existing_item = next((i for i in existing_items if i.product.id == item.product_id), None)
        
        if existing_item:
            # Si el producto ya está en el carrito, incrementar la cantidad
            new_quantity = existing_item.quantity + item.quantity
            updated = cart_repository.upsert(db, current_user.id, item.product_id, new_quantity)
        else:
            # Si el producto no está en el carrito, agregarlo
            updated = cart_repository.upsert(db, current_user.id, item.product_id, item.quantity)
        
        return updated
    except Exception as e:
        # Si ya es HTTPException, propagarla
        if isinstance(e, HTTPException):
            raise
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No se pudo agregar el producto al carrito"
        ) from e


@router.put("", response_model=CartItem)
def update_cart(item: CartUpdate, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    updated = cart_repository.upsert(db, current_user.id, item.product_id, item.quantity)
    return updated


@router.put("/{item_id}", response_model=CartItem)
def update_cart_item_by_id(
    item_id: int, 
    item: CartUpdate, 
    current_user=Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """Actualizar cantidad de un item específico del carrito por ID"""
    updated = cart_repository.upsert(db, current_user.id, item.product_id, item.quantity)
    return updated


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_item_by_id(
    item_id: int, 
    current_user=Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    """Eliminar item del carrito por ID"""
    # Primero necesitamos obtener el producto_id del item
    items = cart_repository.list_by_user(db, current_user.id)
    item_to_remove = next((i for i in items if i.id == item_id), None)
    
    if not item_to_remove:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cart item not found")
    
    cart_repository.remove(db, current_user.id, item_to_remove.product.id)


@router.delete("/product/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_item_by_product(product_id: int, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    """Eliminar item del carrito por ID de producto"""
    cart_repository.remove(db, current_user.id, product_id)


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
def clear_cart(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    """Limpiar todo el carrito del usuario"""
    items = cart_repository.list_by_user(db, current_user.id)
    for item in items:
        cart_repository.remove(db, current_user.id, item.product.id)


@router.post("/checkout", response_model=CheckoutResponse)
async def perform_checkout(
    payload: CheckoutRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        result = await checkout(
            session=db,
            user_id=current_user.id,
            payment_method_id=payload.payment_method_id,
            shipping_address=payload.shipping_address,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    # result.order es una entidad Order; devolver su id
    return CheckoutResponse(order_id=result.order.id, provider_reference=result.provider_reference)
