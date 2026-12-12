import pytest
from shop.cart import ShoppingCart
from shop.models import Product


def test_add_item_rejects_non_positive_quantity():
    cart = ShoppingCart()
    book = Product(sku="BK-1", name="Python Book", price=25.0)
    with pytest.raises(ValueError):
        cart.add_item(book, 0)


def test_remove_item_deletes_from_cart():
    cart = ShoppingCart()
    book = Product(sku="BK-1", name="Python Book", price=25.0)
    cart.add_item(book, 2)
    cart.remove_item("BK-1")
    assert cart.total_units() == 0
    assert cart.get_subtotal() == 0.0


def test_add_same_item_twice_accumulates_quantity():
    cart = ShoppingCart()
    book = Product(sku="BK-1", name="Python Book", price=25.0)
    cart.add_item(book, 2)
    cart.add_item(book, 3)
    assert cart.items["BK-1"].quantity == 5
    assert cart.total_units() == 5
    assert cart.get_subtotal() == 125.0
