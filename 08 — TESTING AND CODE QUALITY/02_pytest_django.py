import pytest


def calculate_discount(price: float, percentage: float) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative.")

    if not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100.")

    return price - (price * percentage / 100)


def test_calculate_discount():
    assert calculate_discount(100, 10) == 90


def test_full_discount():
    assert calculate_discount(200, 100) == 0


def test_zero_discount():
    assert calculate_discount(100, 0) == 100


def test_invalid_price():
    with pytest.raises(ValueError):
        calculate_discount(-100, 10)


@pytest.mark.parametrize(
    "price, percentage, expected",
    [
        (100, 10, 90),
        (200, 25, 150),
        (50, 0, 50),
    ],
)
def test_discount_scenarios(price, percentage, expected):
    assert calculate_discount(price, percentage) == expected