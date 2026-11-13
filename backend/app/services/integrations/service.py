from __future__ import annotations

from typing import Dict

from sqlalchemy.orm import Session

from app.domain.models.tables import Product, ProductCategoryAssociation
from app.infra.repositories.product_repository import ProductRepository
from app.services.logging.logger import get_logger
from .adapters_registry import get_adapter
from app.core.events import event_bus

logger = get_logger(__name__)
product_repository = ProductRepository()


async def import_products(db: Session, store_name: str) -> dict:
    adapter = get_adapter(store_name)
    await adapter.authenticate()
    imported = 0
    for product in await adapter.fetch_products():
        existing = (
            db.query(Product)
            .filter(Product.name == product.name, Product.store_id == product.store_id)
            .one_or_none()
        )
        if existing:
            existing.price = product.price
            existing.available = product.available
            db.flush()
            logger.info("product.updated", product_id=existing.id)
        else:
            entity = product_repository.create(
                db,
                name=product.name,
                brand=product.brand,
                description=product.description,
                price=product.price,
                specifications=product.specifications,
                image_url=product.image_url,
                available=product.available,
                store_id=product.store_id,
            )
            for category_id in product.category_ids:
                db.add(
                    ProductCategoryAssociation(product_id=entity.id, category_id=category_id)
                )
            logger.info("product.created", product_id=entity.id)
        imported += 1
    db.flush()
    await event_bus.publish("stock.synced", {"store": store_name, "count": imported})
    return {"imported": imported}
