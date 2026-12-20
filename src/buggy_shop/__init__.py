"""buggy-shop: a small shop library (catalog, cart, coupons, pricing, inventory, orders)."""

from .cart import Cart, CartLine
from .catalog import Catalog, Product
from .coupons import Coupon
from .exceptions import (
    EmptyCartError,
    InvalidCouponError,
    OutOfStockError,
    ShopError,
    UnknownProductError,
)
from .inventory import Inventory
from .orders import Order, OrderLine, checkout
from .pricing import PriceBreakdown
from .pricing import compute_price as price_cart

__all__ = [
    "Cart",
    "CartLine",
    "Catalog",
    "Coupon",
    "EmptyCartError",
    "InvalidCouponError",
    "Inventory",
    "Order",
    "OrderLine",
    "OutOfStockError",
    "PriceBreakdown",
    "Product",
    "ShopError",
    "UnknownProductError",
    "checkout",
    "price_cart",
]
