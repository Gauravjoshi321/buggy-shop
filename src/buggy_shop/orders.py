"""Checkout: reserve stock, price the cart, and return an Order.

If anything fails after stock has been reserved, every reservation is released, so
stock is never lost to a failed checkout.
"""

from dataclasses import dataclass
from datetime import date

from .cart import Cart
from .coupons import Coupon
from .exceptions import EmptyCartError
from .inventory import Inventory
from .pricing import PriceBreakdown, price_cart


@dataclass(frozen=True)
class OrderLine:
    sku: str
    quantity: int


@dataclass(frozen=True)
class Order:
    order_id: str
    lines: tuple[OrderLine, ...]
    pricing: PriceBreakdown


def checkout(
    cart: Cart,
    inventory: Inventory,
    order_id: str,
    coupon: Coupon | None = None,
    today: date | None = None,
) -> Order:
    if cart.is_empty():
        raise EmptyCartError()

    reserved: list[OrderLine] = []
    try:
        for line in cart.lines:
            inventory.reserve(line.product.sku, line.quantity)
            reserved.append(OrderLine(line.product.sku, line.quantity))
        pricing = price_cart(cart, coupon=coupon, today=today)
    except Exception:
        # undo: put back everything reserved so far, then let the error continue
        for item in reserved:
            inventory.release(item.sku, item.quantity)
        raise

    return Order(order_id=order_id, lines=tuple(reserved), pricing=pricing)
