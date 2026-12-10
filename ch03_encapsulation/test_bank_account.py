import pytest

from ch03_encapsulation.bank_account import BankAccount


def test_deposit_and_withdraw():
    acc = BankAccount("Ann", 100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120


def test_withdraw_exact_balance_boundary():
    acc = BankAccount("Ann", 10)
    acc.withdraw(10)
    assert acc.balance == 0


def test_withdraw_too_much_raises():
    acc = BankAccount("Ann", 10)
    with pytest.raises(ValueError):
        acc.withdraw(11)


def test_invalid_amounts_raise():
    acc = BankAccount("Ann")
    with pytest.raises(ValueError):
        acc.deposit(0)
    with pytest.raises(ValueError):
        acc.withdraw(-5)
    with pytest.raises(ValueError):
        BankAccount("Ann", -1)


def test_balance_is_read_only():
    acc = BankAccount("Ann", 10)
    with pytest.raises(AttributeError):
        acc.balance = 1000


def test_history_returns_copy():
    acc = BankAccount("Ann")
    acc.deposit(5)
    h = acc.history()
    h.append(("hack", 1))
    assert acc.history() == [("deposit", 5)]
