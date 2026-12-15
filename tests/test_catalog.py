from decimal import Decimal

import pytest

from buggy_shop import Product, UnknownProductError


def test_product_price_is_converted_to_decimal():
    assert Product("X", "Thing", "12.50").price == Decimal("12.50")


def test_product_rejects_negative_price():
    with pytest.raises(ValueError):
        Product("X", "Thing", Decimal("-1"))


def test_catalog_finds_product_by_sku(catalog, pen):
    assert catalog.get("PEN") == pen
    assert len(catalog) == 3


def test_catalog_unknown_sku_raises(catalog):
    with pytest.raises(UnknownProductError):
        catalog.get("NOPE")
