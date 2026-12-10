"""Задача 9.1: ієрархія банківських винятків та клас Account."""


class BankError(Exception):
    """Базовий виняток для всіх банківських помилок."""


class InsufficientFundsError(BankError):
    """Недостатньо коштів на рахунку.

    Атрибути: balance — поточний баланс, needed — потрібна сума.
    """

    def __init__(self, balance, needed):
        self.balance = balance
        self.needed = needed
        super().__init__(f"Недостатньо коштів: баланс {balance}, потрібно {needed}")


class AccountClosedError(BankError):
    """Операція над закритим рахунком."""

    def __init__(self, message="Рахунок закрито"):
        self.message = message
        super().__init__(message)


class InvalidAmountError(BankError):
    """Некоректна сума операції (не додатна)."""

    def __init__(self, amount):
        self.amount = amount
        super().__init__(f"Некоректна сума: {amount}")


class Account:
    """Банківський рахунок із поповненням, зняттям та закриттям."""

    def __init__(self, balance=0):
        """Створює відкритий рахунок з початковим балансом."""
        self.balance = balance
        self.closed = False

    def _check_open(self):
        """Кидає AccountClosedError, якщо рахунок закрито."""
        if self.closed:
            raise AccountClosedError()

    def deposit(self, amount):
        """Поповнює рахунок на додатну суму."""
        self._check_open()
        if amount <= 0:
            raise InvalidAmountError(amount)
        self.balance += amount

    def withdraw(self, amount):
        """Знімає кошти; кидає InsufficientFundsError, якщо їх бракує."""
        self._check_open()
        if amount <= 0:
            raise InvalidAmountError(amount)
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount

    def close(self):
        """Закриває рахунок; повторне закриття — помилка."""
        self._check_open()
        self.closed = True


if __name__ == "__main__":
    acc = Account(100)
    for action in (lambda: acc.withdraw(500), lambda: acc.deposit(-1), acc.close, acc.close):
        try:
            action()
        except BankError as e:
            print(type(e).__name__, "->", e)
