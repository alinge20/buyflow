from decimal import Decimal

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.domain.models.base import Base
from app.domain.models.tables import CommissionRule
from app.services.pricing.engine import PricingEngine


def test_pricing_engine_applies_ceiling(monkeypatch):
    engine = create_engine("sqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)
    session_local = sessionmaker(bind=engine, class_=Session)
    session = session_local()

    rule = CommissionRule(store_id=1, percentage=Decimal("10"), epsilon=Decimal("5.00"))
    session.add(rule)
    session.commit()

    engine_service = PricingEngine()
    price = engine_service.compute_final_price(
        session=session,
        base_price=Decimal("100"),
        competitor_prices=[Decimal("102")],
        store_id=1,
        category_id=None,
    )

    # El precio no puede superar el menor competidor más el margen epsilon: 102 + 5.
    assert price == Decimal("107")
