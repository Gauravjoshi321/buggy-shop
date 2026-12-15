"""Money helpers.

Amounts are always Decimal, never float: 0.1 + 0.2 != 0.3 in floating point.
Intermediate values keep full precision; round only when producing a final figure.
"""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
ZERO = Decimal("0.00")


def to_money(value: Decimal | int | str) -> Decimal:
    """Convert to Decimal. Floats are rejected because they are already imprecise."""
    if isinstance(value, float):
        raise TypeError(f"use str or Decimal for money, not float: {value!r}")
    if isinstance(value, Decimal):
        return value
    return Decimal(value)


def round_money(amount: Decimal) -> Decimal:
    """Round to 2 decimal places, halves rounding up (1.845 -> 1.85)."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def percent_of(amount: Decimal, percent: Decimal | int | str) -> Decimal:
    """Return `percent`% of `amount`, unrounded."""
    return amount * to_money(percent) / Decimal(100)


def my_fun(amount: Decimal) -> Decimal:
    """Return `amount` rounded to 2 decimal places."""
    return round_money(amount)
