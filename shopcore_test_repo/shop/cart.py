from shop.models import CartItem, Product


class ShoppingCart:
    """Manages items selected by a customer prior to checkout."""

    def __init__(self) -> None:
        self.items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1) -> CartItem:
        """
        Add `quantity` units of `product` to the cart.
        If the product is already in the cart, its quantity should increase.
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        self.items[product.sku] = CartItem(product=product, quantity=quantity)
        return self.items[product.sku]

    def remove_item(self, sku: str) -> None:
        if sku not in self.items:
            raise KeyError(f"Item '{sku}' not in cart.")
        del self.items[sku]

    def get_subtotal(self) -> float:
        return round(
            sum(item.line_total for item in self.items.values()),
            2,
        )

    def total_units(self) -> int:
        return sum(item.quantity for item in self.items.values())

    def clear(self) -> None:
        self.items.clear()
