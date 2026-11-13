from __future__ import annotations

from functools import lru_cache

from app.infra.adapters.interfaces import MarketplaceAdapter
from app.infra.adapters.mock_marketplace import MockMarketplaceAdapter

ADAPTERS = {
    "amazon": MockMarketplaceAdapter("Amazon", store_id=1, category_id=1),
    "mercadolibre": MockMarketplaceAdapter("MercadoLibre", store_id=2, category_id=2),
    "alkosto": MockMarketplaceAdapter("Alkosto", store_id=3, category_id=3),
    "ebay": MockMarketplaceAdapter("eBay", store_id=4, category_id=4),
    "falabella": MockMarketplaceAdapter("Falabella", store_id=5, category_id=5),
}


@lru_cache
def get_adapter(name: str) -> MarketplaceAdapter:
    key = name.lower()
    if key not in ADAPTERS:
        raise ValueError(f"Adapter {name} not configured")
    return ADAPTERS[key]
