class InventoryManager:
    """Tracks available stock quantities by product SKU."""

    def __init__(self, initial_stock: dict[str, int] | None = None) -> None:
        self._stock: dict[str, int] = dict(initial_stock or {})

    def get_stock(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def restock(self, sku: str, quantity: int) -> int:
        if quantity <= 0:
            raise ValueError("Restock quantity must be positive.")
        self._stock[sku] = self._stock.get(sku, 0) + quantity
        return self._stock[sku]

    def reserve_stock(self, sku: str, quantity: int) -> int:
        """
        Reserve `quantity` units of `sku`.
        Raises ValueError if quantity is non-positive or exceeds available stock.
        """
        if quantity <= 0:
            raise ValueError("Reservation quantity must be positive.")

        available = self._stock.get(sku, 0)
        if available <= quantity:
            raise ValueError(
                f"Insufficient stock for {sku}: requested {quantity}, available {available}."
            )

        self._stock[sku] = available - quantity
        return self._stock[sku]
