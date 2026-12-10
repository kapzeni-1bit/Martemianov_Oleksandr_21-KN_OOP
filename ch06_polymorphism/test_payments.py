import pytest
from ch06_polymorphism.payments import Card, PayPal, Crypto, cheapest


def test_pay_each_method():
    assert Card().pay(1000) == (1015.0, 15.0)
    assert PayPal().pay(1000) == (1035.0, 35.0)
    assert Crypto().pay(1000) == (1005.0, 5.0)


def test_cheapest():
    assert isinstance(cheapest([Card(), PayPal(), Crypto()], 1000), Crypto)


def test_cheapest_empty():
    with pytest.raises(ValueError):
        cheapest([], 100)


@pytest.mark.parametrize("amount", [0, -10])
def test_invalid_amount(amount):
    with pytest.raises(ValueError):
        Card().pay(amount)


def test_small_amount_paypal_fixed_fee():
    assert PayPal().pay(1) == (6.03, 5.03)
