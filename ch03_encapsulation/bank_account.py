"""Задача 3.1: банківський рахунок із захищеним балансом."""


class BankAccount:
    """Рахунок із власником і балансом (баланс лише для читання)."""

    def __init__(self, owner, balance=0):
        """Створює рахунок. Початковий баланс не може бути від'ємним."""
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Власник має бути непорожнім рядком")
        if balance < 0:
            raise ValueError("Початковий баланс не може бути від'ємним")
        self._owner = owner.strip()
        self._balance = balance
        self._history = []
        if balance:
            self._history.append(("open", balance))

    @property
    def owner(self):
        """Ім'я власника (лише читання)."""
        return self._owner

    @property
    def balance(self):
        """Поточний баланс (лише читання)."""
        return self._balance

    def deposit(self, amount):
        """Поповнює рахунок на додатну суму."""
        if amount <= 0:
            raise ValueError("Сума поповнення має бути додатною")
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount):
        """Знімає кошти; баланс не може стати нижчим за 0."""
        if amount <= 0:
            raise ValueError("Сума зняття має бути додатною")
        if amount > self._balance:
            raise ValueError("Недостатньо коштів")
        self._balance -= amount
        self._history.append(("withdraw", amount))

    def history(self):
        """Повертає копію списку операцій."""
        return list(self._history)


if __name__ == "__main__":
    acc = BankAccount("Олена", 100)
    acc.deposit(50)
    acc.withdraw(30)
    print(acc.owner, acc.balance)
    print(acc.history())
    try:
        acc.withdraw(1000)
    except ValueError as e:
        print("Помилка:", e)
