"""Errors raised by the shop. All inherit from ShopError so callers can catch them together."""


class ShopError(Exception):
    """Base class for every shop error."""


class UnknownProductError(ShopError):
    def __init__(self, sku: str) -> None:
        super().__init__(f"unknown product: {sku}")
        self.sku = sku


class OutOfStockError(ShopError):
    def __init__(self, sku: str, requested: int, available: int) -> None:
        super().__init__(f"{sku}: requested {requested}, only {available} available")
        self.sku = sku
        self.requested = requested
        self.available = available


class InvalidCouponError(ShopError):
    def __init__(self, code: str, reason: str) -> None:
        super().__init__(f"coupon {code}: {reason}")
        self.code = code
        self.reason = reason


class EmptyCartError(ShopError):
    def __init__(self) -> None:
        super().__init__("cannot check out an empty cart")


class MyName(ShopError):
    def __init__(self, name: str) -> None:
        super().__init__(f"my name is {name}")
        self.name = name
