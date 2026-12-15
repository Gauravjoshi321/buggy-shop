from decimal import Decimal

import pytest

from buggy_shop import Cart, Coupon, Product, price_cart


def test_price_without_coupon(cart):
    p = price_cart(cart)
    assert p.subtotal == Decimal("65.50")
    assert p.discount == Decimal("0.00")
    assert p.tax == Decimal("11.79")
    assert p.total == Decimal("77.29")


def test_discount_is_applied_before_tax(cart, today):
    coupon = Coupon("TEN", "percent", Decimal(10), min_spend=Decimal(50))
    p = price_cart(cart, coupon=coupon, today=today)
    assert p.discount == Decimal("6.55")
    assert p.taxable == Decimal("58.95")
    assert p.tax == Decimal("10.61")
    assert p.total == Decimal("69.56")


def test_tax_rounds_half_up():
    cart = Cart()
    cart.add(Product("X", "Eraser", Decimal("10.25")))
    p = price_cart(cart)
    assert p.tax == Decimal("1.85"), "10.25 * 18% = 1.845 rounds up"
    assert p.total == Decimal("12.10")


def test_total_equals_taxable_plus_tax(cart, today):
    p = price_cart(cart, coupon=Coupon("FLAT5", "flat", Decimal(5)), today=today)
    assert p.total == p.taxable + p.tax


def test_coupon_requires_today(cart):
    with pytest.raises(ValueError, match="today"):
        price_cart(cart, coupon=Coupon("TEN", "percent", Decimal(10)))
