from decimal import Decimal

import pytest

from buggy_shop import Cart


def test_new_cart_is_empty():
    cart = Cart()
    assert cart.is_empty()
    assert cart.item_count == 0
    assert cart.subtotal() == Decimal("0.00")


def test_add_defaults_to_one(pen):
    cart = Cart()
    cart.add(pen)
    assert cart.item_count == 1


def test_add_same_product_merges_into_one_line(pen):
    cart = Cart()
    cart.add(pen, 2)
    cart.add(pen, 1)
    assert len(cart.lines) == 1
    assert cart.item_count == 3


@pytest.mark.parametrize("quantity", [0, -1])
def test_add_rejects_non_positive_quantity(pen, quantity):
    with pytest.raises(ValueError):
        Cart().add(pen, quantity)


def test_subtotal_sums_all_lines(cart):
    assert cart.subtotal() == Decimal("65.50")


def test_line_total_is_price_times_quantity(pen):
    cart = Cart()
    cart.add(pen, 3)
    assert cart.lines[0].total == Decimal("30.00")


def test_update_quantity_sets_exact_value(cart, pen):
    cart.update_quantity(pen, 4)
    assert cart.item_count == 5, "4 pens + 1 notebook"
    assert cart.subtotal() == Decimal("85.50")


def test_update_quantity_to_zero_removes_line(cart, pen):
    cart.update_quantity(pen, 0)
    assert [line.product.sku for line in cart.lines] == ["NBK"]


def test_update_quantity_negative_is_rejected_and_keeps_line(cart, pen):
    with pytest.raises(ValueError):
        cart.update_quantity(pen, -1)
    assert cart.item_count == 3


def test_remove_takes_product_out(cart, notebook):
    cart.remove(notebook)
    assert cart.item_count == 2
    assert cart.subtotal() == Decimal("20.00")


def test_update_or_remove_missing_product_raises(pen, bag):
    cart = Cart()
    cart.add(pen)
    with pytest.raises(KeyError):
        cart.update_quantity(bag, 1)
    with pytest.raises(KeyError):
        cart.remove(bag)


def test_changing_lines_copy_does_not_change_cart(cart):
    cart.lines.clear()
    assert not cart.is_empty()
    assert cart.item_count == 3


def test_carts_do_not_share_state(pen):
    first = Cart()
    first.add(pen)
    second = Cart()
    assert second.is_empty(), "a new cart must not contain items from another cart"
