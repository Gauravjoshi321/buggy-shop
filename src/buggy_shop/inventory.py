"""Stock levels per SKU. Reserving takes units out of stock; releasing puts them back."""

from .exceptions import OutOfStockError


class Inventory:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        # copy, so changes here never leak into the caller's dict
        self._stock: dict[str, int] = dict(stock or {})

    def available(self, sku: str) -> int:
        """Units in stock. Unknown SKUs have 0."""
        return self._stock.get(sku, 0)

    def restock(self, sku: str, quantity: int) -> None:
        self._check_positive(quantity)
        self._stock[sku] = self.available(sku) + quantity

    def reserve(self, sku: str, quantity: int) -> None:
        """Take units out of stock for an order. Raises OutOfStockError if there are too few."""
        self._check_positive(quantity)
        available = self.available(sku)
        if quantity > available:
            raise OutOfStockError(sku, quantity, available)
        self._stock[sku] = available - quantity

    def release(self, sku: str, quantity: int) -> None:
        """Put reserved units back, e.g. when a checkout fails."""
        self._check_positive(quantity)
        self._stock[sku] = self.available(sku) + quantity

    @staticmethod
    def _check_positive(quantity: int) -> None:
        if quantity <= 0:
            raise ValueError(f"quantity must be positive, got {quantity}")
