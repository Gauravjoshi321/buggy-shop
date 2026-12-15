from datetime import date
from decimal import Decimal

import pytest

from buggy_shop import Coupon, InvalidCouponError
from buggy_shop.coupons import discount_for


def test_percent_coupon(today):
    coupon = Coupon("TEN", "percent", Decimal(10))
    assert discount_for(coupon, Decimal("200.00"), today) == Decimal("20.00")


def test_flat_coupon(today):
    coupon = Coupon("FIFTY", "flat", Decimal(50))
    assert discount_for(coupon, Decimal("200.00"), today) == Decimal(50)


def test_flat_coupon_never_exceeds_subtotal(today):
    coupon = Coupon("FIFTY", "flat", Decimal(50))
    assert discount_for(coupon, Decimal("30.00"), today) == Decimal("30.00")


def test_min_spend_exactly_met_is_valid(today):
    coupon = Coupon("MIN100", "flat", Decimal(10), min_spend=Decimal(100))
    assert discount_for(coupon, Decimal("100.00"), today) == Decimal(10)


def test_below_min_spend_is_rejected(today):
    coupon = Coupon("MIN100", "flat", Decimal(10), min_spend=Decimal(100))
    with pytest.raises(InvalidCouponError, match="minimum spend"):
        discount_for(coupon, Decimal("99.99"), today)


def test_coupon_valid_on_its_expiry_date(today):
    coupon = Coupon("LASTDAY", "percent", Decimal(5), expires_on=today)
    assert discount_for(coupon, Decimal("100.00"), today) == Decimal("5.00")


def test_expired_coupon_is_rejected():
    coupon = Coupon("OLD", "percent", Decimal(5), expires_on=date(2026, 1, 14))
    with pytest.raises(InvalidCouponError, match="expired"):
        discount_for(coupon, Decimal("100.00"), date(2026, 1, 15))


@pytest.mark.parametrize("value", ["0", "101", "-5"])
def test_percent_out_of_range_is_invalid(value):
    with pytest.raises(ValueError):
        Coupon("BAD", "percent", Decimal(value))


def test_unknown_coupon_kind_is_invalid():
    with pytest.raises(ValueError):
        Coupon("BAD", "bogo", Decimal(1))
