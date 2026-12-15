"""Shopping cart: one line per product, with a quantity."""

from decimal import Decimal

from .catalog import Product
from .money import ZERO


class CartLine:
    def __init__(self, product: Product, quantity: int) -> None:
        self.product = product
        self.quantity = quantity

    @property
    def total(self) -> Decimal:
        """Price of this line: unit price x quantity."""
        return self.product.price * self.quantity


class Cart:
    def __init__(self) -> None:
        # private: outside code reads it through the `lines` property, which returns a copy
        self._lines: list[CartLine] = []

    def add(self, product: Product, quantity: int = 1) -> None:
        """Add a product to the cart, or increase its quantity if already present."""
        if quantity <= 0:
            raise ValueError(f"quantity must be positive, got {quantity}")

        line = self._find(product)
        if line is None:
            self._lines.append(CartLine(product, quantity))
        else:
            line.quantity += quantity

    def update_quantity(self, product: Product, quantity: int) -> None:
        """Set a product's quantity. 0 removes it; the product must already be in the cart."""
        if quantity < 0:
            raise ValueError(f"quantity cannot be negative, got {quantity}")

        line = self._find(product)
        if line is None:
            raise KeyError(product.sku)
        if quantity == 0:
            self._lines.remove(line)
        else:
            line.quantity = quantity

    def remove(self, product: Product) -> None:
        """Remove a product from the cart. The product must be in the cart."""
        line = self._find(product)
        if line is None:
            raise KeyError(product.sku)
        self._lines.remove(line)

    @property
    def lines(self) -> list[CartLine]:
        """A copy of the cart's lines, so callers can't change the cart by editing it."""
        return list(self._lines)

    @property
    def item_count(self) -> int:
        """Total number of items, calculated from the lines so it can never go stale."""
        return sum(line.quantity for line in self._lines)

    def is_empty(self) -> bool:
        """Return True if the cart is empty, False otherwise."""
        return len(self._lines) == 0

    def subtotal(self) -> Decimal:
        """Sum of all line totals. An empty cart is Decimal("0.00"), not int 0."""
        return sum((line.total for line in self._lines), ZERO)

    def _find(self, product: Product) -> CartLine | None:
        """The line holding this product, or None if it isn't in the cart."""
        for line in self._lines:
            if line.product.sku == product.sku:
                return line
        return None
