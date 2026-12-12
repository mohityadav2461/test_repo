import pytest
from shop.cart import ShoppingCart
from shop.checkout import CheckoutService
from shop.inventory import InventoryManager
from shop.models import Product
from shop.pricing import PricingEngine


def test_checkout_rejects_empty_cart():
    inv = InventoryManager({"MUG-1": 10})
    service = CheckoutService(inventory=inv, pricing=PricingEngine())
    with pytest.raises(ValueError, match="empty cart"):
        service.checkout(ShoppingCart())


def test_checkout_creates_order_with_items_and_clears_cart():
    inv = InventoryManager({"MUG-1": 10})
    cart = ShoppingCart()
    mug = Product(sku="MUG-1", name="Coffee Mug", price=15.0)
    cart.add_item(mug, 2)

    service = CheckoutService(inventory=inv, pricing=PricingEngine(), tax_rate=0.10)
    order = service.checkout(cart)

    assert len(order.items) == 1
    assert order.subtotal == 30.0
    assert order.total == 33.0
    assert inv.get_stock("MUG-1") == 8
    assert len(cart.items) == 0
