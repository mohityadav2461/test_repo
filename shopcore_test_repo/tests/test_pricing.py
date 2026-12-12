import pytest
from shop.pricing import PricingEngine


def test_calculate_total_no_discount_no_tax():
    engine = PricingEngine()
    assert engine.calculate_total(200.0) == 200.0


def test_calculate_total_rejects_invalid_discount():
    engine = PricingEngine()
    with pytest.raises(ValueError):
        engine.calculate_total(100.0, discount_percent=150.0)


def test_calculate_total_applies_percentage_discount_then_tax():
    engine = PricingEngine()
    total = engine.calculate_total(250.0, discount_percent=20.0, tax_rate=0.10)
    assert total == 220.0
