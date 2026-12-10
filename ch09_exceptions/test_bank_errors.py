import pytest

from ch09_exceptions.bank_errors import (
    Account, AccountClosedError, BankError, InsufficientFundsError, InvalidAmountError,
)


def test_deposit_and_withdraw():
    acc = Account(100)
    acc.deposit(50)
    acc.withdraw(150)
    assert acc.balance == 0  # граничний випадок: знято все


def test_insufficient_funds_attributes():
    acc = Account(10)
    with pytest.raises(InsufficientFundsError) as info:
        acc.withdraw(30)
    assert info.value.balance == 10
    assert info.value.needed == 30
    assert acc.balance == 10


def test_closed_account():
    acc = Account(5)
    acc.close()
    with pytest.raises(AccountClosedError):
        acc.deposit(1)
    with pytest.raises(AccountClosedError):
        acc.close()


def test_invalid_amount():
    with pytest.raises(InvalidAmountError) as info:
        Account().deposit(0)
    assert info.value.amount == 0


def test_bank_error_catches_all():
    acc = Account(1)
    acc.close()
    for action in (lambda: acc.deposit(1), lambda: Account().withdraw(5), lambda: Account().deposit(-1)):
        with pytest.raises(BankError):
            action()
