from decimal import Decimal

import pytest

from buggy_shop import (
    Cart,
    Coupon,
    EmptyCartError,
    InvalidCouponError,
    OrderLine,
    OutOfStockError,
    checkout,
)


def test_checkout_reserves_stock_and_prices_order(cart, inventory):
    order = checkout(cart, inventory, order_id="ORD-1")
    assert order.order_id == "ORD-1"
    assert order.lines == (OrderLine("PEN", 2), OrderLine("NBK", 1))
    assert order.pricing.total == Decimal("77.29")
    assert inventory.available("PEN") == 3
    assert inventory.available("NBK") == 2


def test_checkout_with_coupon(cart, inventory, today):
    coupon = Coupon("TEN", "percent", Decimal(10))
    order = checkout(cart, inventory, order_id="ORD-2", coupon=coupon, today=today)
    assert order.pricing.total == Decimal("69.56")


def test_empty_cart_cannot_check_out(inventory):
    with pytest.raises(EmptyCartError):
        checkout(Cart(), inventory, order_id="ORD-3")


def test_out_of_stock_releases_earlier_reservations(pen, bag, inventory):
    cart = Cart()
    cart.add(pen, 2)  # reserved first...
    cart.add(bag, 1)  # ...then this fails (0 in stock)
    with pytest.raises(OutOfStockError):
        checkout(cart, inventory, order_id="ORD-4")
    assert inventory.available("PEN") == 5, "pens must be released after a failed checkout"


def test_invalid_coupon_releases_all_stock(cart, inventory, today):
    coupon = Coupon("BIG", "flat", Decimal(100), min_spend=Decimal(1000))
    with pytest.raises(InvalidCouponError):
        checkout(cart, inventory, order_id="ORD-5", coupon=coupon, today=today)
    assert inventory.available("PEN") == 5
    assert inventory.available("NBK") == 3
