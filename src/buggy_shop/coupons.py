"""Coupons: percent-off or flat-off, with optional minimum spend and expiry date.

`today` is always passed in rather than read from the clock, so results are deterministic.
"""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Literal

from .exceptions import InvalidCouponError
from .money import ZERO, percent_of, to_money


@dataclass(frozen=True)
class Coupon:
    code: str
    kind: Literal["percent", "flat"]
    value: Decimal
    min_spend: Decimal = ZERO
    expires_on: date | None = None

    def __post_init__(self) -> None:
        if self.kind not in ("percent", "flat"):
            raise ValueError(f"{self.code}: unknown coupon kind {self.kind!r}")
        value = to_money(self.value)
        if self.kind == "percent" and not (0 < value <= 100):
            raise ValueError(f"{self.code}: percent must be in (0, 100], got {value}")
        if self.kind == "flat" and value <= 0:
            raise ValueError(f"{self.code}: flat amount must be positive, got {value}")
        object.__setattr__(self, "value", value)
        object.__setattr__(self, "min_spend", to_money(self.min_spend))


def validate(coupon: Coupon, subtotal: Decimal, today: date) -> None:
    """Raise InvalidCouponError if the coupon can't be used. Valid through its expiry date."""
    if coupon.expires_on is not None and today > coupon.expires_on:
        raise InvalidCouponError(coupon.code, f"expired on {coupon.expires_on}")
    if subtotal <= coupon.min_spend:
        raise InvalidCouponError(coupon.code, f"minimum spend is {coupon.min_spend}")


def discount_for(coupon: Coupon, subtotal: Decimal, today: date) -> Decimal:
    """Return the unrounded discount. A discount never exceeds the subtotal."""
    validate(coupon, subtotal, today)
    if coupon.kind == "percent":
        return percent_of(subtotal, coupon.value)
    return min(coupon.value, subtotal)
