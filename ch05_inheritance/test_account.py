import pytest
from ch05_inheritance.account import (Account, CheckingAccount,
                                      InsufficientFundsError, SavingsAccount)


def test_withdraw_basic_and_boundary():
    a = Account(100)
    a.withdraw(100)
    assert a.balance == 0
    with pytest.raises(InsufficientFundsError):
        a.withdraw(1)


def test_savings_interest():
    s = SavingsAccount(1000, 5)
    s.add_interest()
    assert s.balance == 1050


def test_checking_overdraft():
    c = CheckingAccount(100, 50)
    c.withdraw(150)
    assert c.balance == -50
    with pytest.raises(InsufficientFundsError):
        c.withdraw(1)


def test_isinstance():
    assert isinstance(SavingsAccount(), Account)
    assert isinstance(CheckingAccount(), Account)
    assert not isinstance(SavingsAccount(), CheckingAccount)


def test_invalid():
    with pytest.raises(ValueError):
        Account(-1)
    with pytest.raises(ValueError):
        Account(10).withdraw(0)
    with pytest.raises(ValueError):
        SavingsAccount(10, -1)
    with pytest.raises(ValueError):
        CheckingAccount(10, -5)
