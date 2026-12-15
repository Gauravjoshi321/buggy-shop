"""Shared fixtures. Everything is fixed (prices, stock, today's date) so tests are deterministic."""

from datetime import date
from decimal import Decimal

import pytest

from buggy_shop import Cart, Catalog, Inventory, Product


@pytest.fixture
def pen() -> Product:
    return Product("PEN", "Gel pen", Decimal("10.00"), "stationery")


@pytest.fixture
def notebook() -> Product:
    return Product("NBK", "A5 notebook", Decimal("45.50"), "stationery")


@pytest.fixture
def bag() -> Product:
    return Product("BAG", "Laptop bag", Decimal("899.00"), "bags")


@pytest.fixture
def catalog(pen: Product, notebook: Product, bag: Product) -> Catalog:
    return Catalog([pen, notebook, bag])


@pytest.fixture
def inventory() -> Inventory:
    return Inventory({"PEN": 5, "NBK": 3, "BAG": 0})


@pytest.fixture
def cart(pen: Product, notebook: Product) -> Cart:
    """2 pens + 1 notebook = 65.50"""
    c = Cart()
    c.add(pen, 2)
    c.add(notebook, 1)
    return c


@pytest.fixture
def today() -> date:
    return date(2026, 1, 15)
