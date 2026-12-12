from datetime import date
import pytest
from shop.coupons import CouponService


def test_valid_uppercase_coupon():
    svc = CouponService()
    svc.register_coupon("SAVE15", 15.0, date(2027, 12, 31))
    assert svc.get_discount_percent("SAVE15", date(2026, 12, 1)) == 15.0


def test_expired_coupon_raises():
    svc = CouponService()
    svc.register_coupon("OLD10", 10.0, date(2025, 1, 1))
    with pytest.raises(ValueError, match="expired"):
        svc.get_discount_percent("OLD10", date(2026, 12, 1))


def test_coupon_lookup_is_case_insensitive():
    svc = CouponService()
    svc.register_coupon("WELCOME20", 20.0, date(2027, 12, 31))
    assert svc.get_discount_percent("  welcome20 ", date(2026, 12, 1)) == 20.0
