from datetime import date
import uuid

from shop.cart import ShoppingCart
from shop.coupons import CouponService
from shop.inventory import InventoryManager
from shop.models import Order
from shop.pricing import PricingEngine


class CheckoutService:
    """Coordinates stock reservation, pricing, and order creation."""

    def __init__(
        self,
        inventory: InventoryManager,
        pricing: PricingEngine,
        coupons: CouponService | None = None,
        tax_rate: float = 0.0,
    ) -> None:
        self.inventory = inventory
        self.pricing = pricing
        self.coupons = coupons
        self.tax_rate = tax_rate

    def checkout(
        self,
        cart: ShoppingCart,
        coupon_code: str | None = None,
        today: date | None = None,
    ) -> Order:
        if not cart.items:
            raise ValueError("Cannot checkout an empty cart.")

        discount_percent = 0.0
        if coupon_code:
            if self.coupons is None:
                raise ValueError("Coupon service is not configured.")
            discount_percent = self.coupons.get_discount_percent(
                coupon_code, today or date.today()
            )

        for sku, item in cart.items.items():
            self.inventory.reserve_stock(sku, item.quantity)

        cart.clear()

        order_items = list(cart.items.values())
        subtotal = cart.get_subtotal()
        total = self.pricing.calculate_total(
            subtotal=subtotal,
            discount_percent=discount_percent,
            tax_rate=self.tax_rate,
        )

        return Order(
            order_id=f"ORD-{uuid.uuid4().hex[:8].upper()}",
            items=order_items,
            subtotal=subtotal,
            discount_percent=discount_percent,
            total=total,
        )
