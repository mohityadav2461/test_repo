import pytest
from shop.inventory import InventoryManager


def test_restock_increases_available_stock():
    inv = InventoryManager({"SKU-1": 5})
    assert inv.restock("SKU-1", 3) == 8
    assert inv.get_stock("SKU-1") == 8


def test_reserve_stock_rejects_excess_quantity():
    inv = InventoryManager({"SKU-1": 4})
    with pytest.raises(ValueError, match="Insufficient stock"):
        inv.reserve_stock("SKU-1", 5)


def test_reserve_exact_remaining_stock_succeeds():
    inv = InventoryManager({"SKU-1": 4})
    remaining = inv.reserve_stock("SKU-1", 4)
    assert remaining == 0
    assert inv.get_stock("SKU-1") == 0
