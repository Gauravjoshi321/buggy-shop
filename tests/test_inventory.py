import pytest

from buggy_shop import Inventory, OutOfStockError


def test_reserve_reduces_stock(inventory):
    inventory.reserve("PEN", 2)
    assert inventory.available("PEN") == 3


def test_reserve_more_than_available_raises_and_keeps_stock(inventory):
    with pytest.raises(OutOfStockError) as exc:
        inventory.reserve("NBK", 4)
    assert exc.value.available == 3
    assert inventory.available("NBK") == 3


def test_release_returns_stock(inventory):
    inventory.reserve("PEN", 2)
    inventory.release("PEN", 2)
    assert inventory.available("PEN") == 5


@pytest.mark.parametrize("quantity", [0, -1])
def test_non_positive_quantity_is_rejected(inventory, quantity):
    with pytest.raises(ValueError):
        inventory.reserve("PEN", quantity)


def test_unknown_sku_has_zero_stock(inventory):
    assert inventory.available("NOPE") == 0


def test_inventory_copies_the_stock_dict():
    stock = {"PEN": 5}
    inventory = Inventory(stock)
    inventory.reserve("PEN", 1)
    assert stock == {"PEN": 5}, "the caller's dict must not change"
