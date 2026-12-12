from shop.analytics import OrderAnalytics
from shop.models import Order


def test_total_revenue_sums_order_totals():
    orders = [
        Order(order_id="ORD-1", total=45.5),
        Order(order_id="ORD-2", total=54.5),
    ]
    assert OrderAnalytics.total_revenue(orders) == 100.0


def test_average_order_value_non_empty():
    orders = [
        Order(order_id="ORD-1", total=30.0),
        Order(order_id="ORD-2", total=60.0),
    ]
    assert OrderAnalytics.average_order_value(orders) == 45.0


def test_average_order_value_empty_returns_zero():
    assert OrderAnalytics.average_order_value([]) == 0.0
