"""Задача 7.2: шаблонний метод Report.build()."""
from abc import ABC, abstractmethod


class Report(ABC):
    """Звіт: build() = шапка + рядки + підвал (шаблонний метод)."""

    @abstractmethod
    def header(self) -> str:
        """Шапка звіту."""

    @abstractmethod
    def rows(self) -> list:
        """Рядки звіту."""

    def footer(self) -> str:
        """Підвал за замовчуванням."""
        return "--- кінець звіту ---"

    def build(self) -> str:
        return "\n".join([self.header(), *self.rows(), self.footer()])


class SalesReport(Report):
    """Продажі: словник товар -> сума; у підвалі сума «Разом»."""

    def __init__(self, sales: dict):
        if any(v < 0 for v in sales.values()):
            raise ValueError("Сума не може бути від'ємною")
        self.sales = dict(sales)

    def header(self) -> str:
        return "=== Звіт про продажі ==="

    def rows(self) -> list:
        return [f"{name}: {amount}" for name, amount in self.sales.items()]

    def footer(self) -> str:
        return f"Разом: {sum(self.sales.values())}"


class InventoryReport(Report):
    """Склад: список (товар, кількість); підвал за замовчуванням."""

    def __init__(self, items: list):
        self.items = list(items)

    def header(self) -> str:
        return "=== Звіт про склад ==="

    def rows(self) -> list:
        return [f"{name}: {qty} шт." for name, qty in self.items]


if __name__ == "__main__":
    print(SalesReport({"хліб": 100, "молоко": 250}).build())
    print(InventoryReport([("хліб", 5), ("молоко", 0)]).build())
