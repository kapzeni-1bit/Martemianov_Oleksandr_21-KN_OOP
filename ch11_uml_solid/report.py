"""Задача 11.4 (S): розділення «товстого» Report на три відповідальності.

* ReportData      — лише обчислення статистики;
* TextFormatter / CsvFormatter — лише форматування;
* Saver (див. report_savers.py) — лише збереження.
"""
from abc import ABC, abstractmethod


class LegacyReport:
    """«Поганий» код: рахує, форматує і зберігає в одному класі."""

    def __init__(self, numbers):
        self.numbers = list(numbers)

    def sum(self):
        return sum(self.numbers)

    def avg(self):
        return sum(self.numbers) / len(self.numbers)

    def to_text(self):
        return f"sum={self.sum()}, avg={self.avg()}"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.to_text())


class ReportData:
    """Тільки дані та статистика."""

    def __init__(self, numbers):
        values = list(numbers)
        for v in values:
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise TypeError(f"Очікується число, отримано {v!r}")
        self._numbers = values

    @property
    def numbers(self) -> tuple:
        return tuple(self._numbers)

    def sum(self):
        return sum(self._numbers)

    def avg(self):
        if not self._numbers:
            raise ValueError("Неможливо обчислити середнє для порожніх даних")
        return sum(self._numbers) / len(self._numbers)


class Formatter(ABC):
    @abstractmethod
    def format(self, data: ReportData) -> str: ...


class TextFormatter(Formatter):
    def format(self, data: ReportData) -> str:
        return f"sum={data.sum()}, avg={data.avg()}"


class CsvFormatter(Formatter):
    def format(self, data: ReportData) -> str:
        return f"sum,avg\n{data.sum()},{data.avg()}"


class Saver(ABC):
    @abstractmethod
    def save(self, content: str) -> None: ...


def make_report(data: ReportData, formatter: Formatter, saver: Saver) -> str:
    """Оркестрація: дані -> форматування -> збереження."""
    text = formatter.format(data)
    saver.save(text)
    return text


if __name__ == "__main__":
    from ch11_uml_solid.report_savers import MemorySaver

    data = ReportData([1, 2, 3, 4])
    saver = MemorySaver()
    print(make_report(data, TextFormatter(), saver))
    print(make_report(data, CsvFormatter(), saver))
    print("Збережено:", saver.saved)
