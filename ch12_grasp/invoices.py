"""Задача 12.7 — Pure Fabrication (GRASP)."""


class Invoice:
    """Рахунок: лише дані, зберігати себе не вміє."""

    def __init__(self, number, amount):
        """Створює рахунок із невід'ємною сумою."""
        if amount < 0:
            raise ValueError("amount must be >= 0")
        self._number = number
        self._amount = amount

    def number(self):
        """Повертає номер рахунку."""
        return self._number

    def amount(self):
        """Повертає суму рахунку."""
        return self._amount


class InvoiceRepository:
    """Pure Fabrication: штучний клас, якого немає в предметній області.
    Бере на себе зберігання, щоб Invoice лишився зв'язним, а
    збереження — замінним."""

    def __init__(self):
        """Створює порожнє сховище."""
        self._data = {}

    def save(self, invoice):
        """Зберігає рахунок; той самий номер замінює запис."""
        self._data[invoice.number()] = invoice

    def find(self, number):
        """Повертає рахунок за номером або None."""
        return self._data.get(number)

    def total_amount(self):
        """Повертає суму всіх збережених рахунків."""
        return sum(i.amount() for i in self._data.values())


if __name__ == "__main__":
    repo = InvoiceRepository()
    repo.save(Invoice(1, 100))
    repo.save(Invoice(1, 150))
    print(repo.find(1).amount(), repo.total_amount())
