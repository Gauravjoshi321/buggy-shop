from decimal import Decimal

import pytest

from buggy_shop.money import percent_of, round_money, to_money


def test_to_money_accepts_str_int_and_decimal():
    assert to_money("19.99") == Decimal("19.99")
    assert to_money(5) == Decimal(5)
    assert to_money(Decimal("7.50")) == Decimal("7.50")


def test_to_money_rejects_float():
    with pytest.raises(TypeError):
        to_money(19.99)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [("1.845", "1.85"), ("1.844", "1.84"), ("2.675", "2.68"), ("0.004", "0.00"), ("10", "10.00")],
)
def test_round_money_rounds_half_up_to_two_places(raw, expected):
    result = round_money(Decimal(raw))
    assert result == Decimal(expected)
    assert str(result) == expected, "always exactly two decimal places"


def test_percent_of_is_unrounded():
    assert percent_of(Decimal("10.25"), 18) == Decimal("1.845")
