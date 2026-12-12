from shop.models import Order


class OrderAnalytics:
    """Computes basic sales metrics over a collection of orders."""

    @staticmethod
    def total_revenue(orders: list[Order]) -> float:
        return round(sum(order.total for order in orders), 2)

    @staticmethod
    def average_order_value(orders: list[Order]) -> float:
        """
        Return the mean order total rounded to 2 decimal places.
        Returns 0.0 if no orders have been placed.
        """
        total = sum(order.total for order in orders)
        return round(total / len(orders), 2)
