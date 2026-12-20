"""Turn a cart into the final bill: subtotal -> discount -> tax -> total.

Order matters: the discount comes off before tax, so tax is charged on what the
customer actually pays.
"""

from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from .cart import Cart
from .coupons import Coupon, discount_for
from .money import ZERO, percent_of, round_money

TAX_RATE = Decimal(18)  # percent (GST)


@dataclass(frozen=True)
class PriceBreakdown:
    subtotal: Decimal
    discount: Decimal
    taxable: Decimal
    tax: Decimal
    total: Decimal


def compute_price(
    cart: Cart,
    coupon: Coupon | None = None,
    today: date | None = None,
    tax_rate: Decimal = TAX_RATE,
) -> PriceBreakdown:
    subtotal = round_money(cart.subtotal())

    discount = ZERO
    if coupon is not None:
        if today is None:
            raise ValueError("today is required when a coupon is applied")
        discount = round_money(discount_for(coupon, subtotal, today))

    taxable = subtotal - discount
    tax = round_money(percent_of(taxable, tax_rate))
    total = taxable + tax

    return PriceBreakdown(
        subtotal=subtotal, discount=discount, taxable=taxable, tax=tax, total=total
    )
