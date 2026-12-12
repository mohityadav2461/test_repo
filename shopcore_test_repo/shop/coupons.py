from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Coupon:
    code: str
    discount_percent: float
    expires_on: date


class CouponService:
    """Stores and validates promotional coupon codes (case-insensitive)."""

    def __init__(self) -> None:
        self._coupons: dict[str, Coupon] = {}

    def register_coupon(
        self, code: str, discount_percent: float, expires_on: date
    ) -> Coupon:
        normalized = code.strip().upper()
        if not normalized:
            raise ValueError("Coupon code cannot be empty.")
        if not (0.0 < discount_percent <= 100.0):
            raise ValueError("discount_percent must be in (0, 100].")

        coupon = Coupon(
            code=normalized,
            discount_percent=discount_percent,
            expires_on=expires_on,
        )
        self._coupons[normalized] = coupon
        return coupon

    def get_discount_percent(self, code: str, today: date) -> float:
        """
        Look up a coupon case-insensitively and return its discount percentage.
        Raises KeyError if unknown or ValueError if expired.
        """
        coupon = self._coupons.get(code)
        if coupon is None:
            raise KeyError(f"Unknown coupon code: {code}")

        if today > coupon.expires_on:
            raise ValueError(f"Coupon '{coupon.code}' expired on {coupon.expires_on}.")

        return coupon.discount_percent
