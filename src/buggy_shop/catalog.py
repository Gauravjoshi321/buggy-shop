"""Products and the catalog that looks them up by SKU."""

from dataclasses import dataclass
from decimal import Decimal

from .exceptions import UnknownProductError
from .money import to_money


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal
    category: str = "general"

    def __post_init__(self) -> None:
        price = to_money(self.price)
        if price < 0:
            raise ValueError(f"{self.sku}: price cannot be negative")
        # frozen dataclass: bypass the immutability guard to store the normalised value
        object.__setattr__(self, "price", price)


class Catalog:
    def __init__(self, products: list[Product] | None = None) -> None:
        self._products: dict[str, Product] = {}
        for product in products or []:
            self.add(product)

    def add(self, product: Product) -> None:
        self._products[product.sku] = product

    def get(self, sku: str) -> Product:
        try:
            return self._products[sku]
        except KeyError:
            raise UnknownProductError(sku) from None

    def __len__(self) -> int:
        return len(self._products)
