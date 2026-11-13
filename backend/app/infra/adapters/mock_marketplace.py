from __future__ import annotations

import asyncio
from decimal import Decimal
from typing import Iterable, List

from app.schemas.product import ProductCreate
from .interfaces import MarketplaceAdapter


class MockMarketplaceAdapter(MarketplaceAdapter):
    def __init__(self, name: str, *, store_id: int, category_id: int = 1, latency_ms: int = 100) -> None:
        self.name = name
        self.latency_ms = latency_ms
        self.store_id = store_id
        self.category_id = category_id

    async def authenticate(self) -> None:
        await asyncio.sleep(self.latency_ms / 1000)

    async def fetch_products(self) -> Iterable[ProductCreate]:
        await asyncio.sleep(self.latency_ms / 1000)
        return [
            ProductCreate(
                name=f"{self.name} Product",
                brand="Mock",
                description="Producto de prueba",
                price=Decimal("100.00"),
                specifications="",
                image_url="https://example.com/mock.jpg",
                available=True,
                store_id=self.store_id,
                category_ids=[self.category_id],
            )
        ]

    async def fetch_stock(self, external_id: str) -> int:
        await asyncio.sleep(self.latency_ms / 1000)
        return 42

    async def place_order(self, payload: dict) -> dict:
        await asyncio.sleep(self.latency_ms / 1000)
        return {"reference": f"{self.name}-ORDER-123", "payload": payload}

    async def track_order(self, order_reference: str) -> dict:
        await asyncio.sleep(self.latency_ms / 1000)
        return {"reference": order_reference, "status": "in_transit"}
