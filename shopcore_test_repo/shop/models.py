from dataclasses import dataclass, field


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float

    def __post_init__(self) -> None:
        if not self.sku or not self.sku.strip():
            raise ValueError("SKU must be non-empty.")
        if self.price < 0:
            raise ValueError("Price cannot be negative.")


@dataclass
class CartItem:
    product: Product
    quantity: int

    @property
    def line_total(self) -> float:
        return round(self.product.price * self.quantity, 2)


@dataclass
class Order:
    order_id: str
    items: list[CartItem] = field(default_factory=list)
    subtotal: float = 0.0
    discount_percent: float = 0.0
    total: float = 0.0
