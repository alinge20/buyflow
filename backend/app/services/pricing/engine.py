from __future__ import annotations

from decimal import Decimal
from typing import Iterable

from app.domain.models.tables import CommissionRule
from app.infra.repositories.commission_rule_repository import CommissionRuleRepository


class PricingEngine:
    def __init__(self, commission_repo: CommissionRuleRepository | None = None) -> None:
        self.commission_repo = commission_repo or CommissionRuleRepository()

    def compute_final_price(
        self,
        *,
        session,
        base_price: Decimal,
        competitor_prices: Iterable[Decimal],
        store_id: int | None,
        category_id: int | None,
    ) -> Decimal:
        minimum_competitor = min(competitor_prices, default=base_price)
        rule = self.commission_repo.find_applicable(session, store_id, category_id)

        margin = Decimal("0.00")
        if rule:
            if rule.percentage is not None:
                margin += base_price * (Decimal(rule.percentage) / Decimal("100"))
            if rule.fixed_amount is not None:
                margin += Decimal(rule.fixed_amount)
            epsilon = Decimal(rule.epsilon)
        else:
            epsilon = Decimal("0.00")

        target_price = base_price + margin
        ceiling_price = Decimal(minimum_competitor) + epsilon
        return min(target_price, ceiling_price)


pricing_engine = PricingEngine()
