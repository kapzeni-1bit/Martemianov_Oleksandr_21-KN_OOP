"""Задача 5.5: банківські рахунки."""


class InsufficientFundsError(ValueError):
    """Недостатньо коштів на рахунку."""


class Account:
    """Рахунок із балансом; зняття не допускає від'ємного балансу."""

    def __init__(self, balance=0):
        if not isinstance(balance, (int, float)) or isinstance(balance, bool) or balance < 0:
            raise ValueError("Початковий баланс має бути невід'ємним числом")
        self.balance = balance

    def deposit(self, amount):
        """Поповнення рахунку."""
        self._check_amount(amount)
        self.balance += amount

    def withdraw(self, amount):
        """Зняття коштів."""
        self._check_amount(amount)
        if amount > self.balance:
            raise InsufficientFundsError("Недостатньо коштів")
        self.balance -= amount

    @staticmethod
    def _check_amount(amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума має бути додатним числом")


class SavingsAccount(Account):
    """Накопичувальний рахунок із відсотком (у %)."""

    def __init__(self, balance=0, rate=0):
        super().__init__(balance)
        if not isinstance(rate, (int, float)) or isinstance(rate, bool) or rate < 0:
            raise ValueError("Відсоток має бути невід'ємним числом")
        self.rate = rate

    def add_interest(self):
        """Нараховує відсоток на баланс."""
        self.balance += self.balance * self.rate / 100


class CheckingAccount(Account):
    """Поточний рахунок із лімітом овердрафту."""

    def __init__(self, balance=0, overdraft=0):
        super().__init__(balance)
        if not isinstance(overdraft, (int, float)) or isinstance(overdraft, bool) or overdraft < 0:
            raise ValueError("Ліміт овердрафту має бути невід'ємним числом")
        self.overdraft = overdraft

    def withdraw(self, amount):
        """Дозволяє йти в мінус до ліміту овердрафту."""
        self._check_amount(amount)
        if amount > self.balance + self.overdraft:
            raise InsufficientFundsError("Перевищено ліміт овердрафту")
        self.balance -= amount


if __name__ == "__main__":
    s = SavingsAccount(1000, 5)
    s.add_interest()
    print("Savings:", s.balance)
    c = CheckingAccount(100, 50)
    c.withdraw(130)
    print("Checking:", c.balance)
    try:
        c.withdraw(100)
    except InsufficientFundsError as e:
        print("Помилка:", e)
