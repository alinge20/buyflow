from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from app.schemas.product import ProductCreate


class MarketplaceAdapter(ABC):
    name: str

    @abstractmethod
    async def authenticate(self) -> None:
        raise NotImplementedError

    @abstractmethod
    async def fetch_products(self) -> Iterable[ProductCreate]:
        raise NotImplementedError

    @abstractmethod
    async def fetch_stock(self, external_id: str) -> int:
        raise NotImplementedError

    @abstractmethod
    async def place_order(self, payload: dict) -> dict:
        raise NotImplementedError

    @abstractmethod
    async def track_order(self, order_reference: str) -> dict:
        raise NotImplementedError
