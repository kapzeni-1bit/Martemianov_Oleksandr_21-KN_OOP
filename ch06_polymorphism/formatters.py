"""Задача 6.5: форматувальники тексту та конвеєр."""
import re
from abc import ABC, abstractmethod


class TextFormatter(ABC):
    """Базовий форматувальник: format(s) -> str."""

    @abstractmethod
    def format(self, s: str) -> str:
        """Повертає перетворений рядок."""


class UpperFormatter(TextFormatter):
    """Верхній регістр."""

    def format(self, s):
        return s.upper()


class ReverseFormatter(TextFormatter):
    """Розвертає рядок."""

    def format(self, s):
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Прибирає пробіли з країв."""

    def format(self, s):
        return s.strip()


class CensorFormatter(TextFormatter):
    """Замінює заборонені слова зірочками (без урахування регістру)."""

    def __init__(self, words):
        self.words = [w for w in words if w]

    def format(self, s):
        for w in self.words:
            s = re.sub(re.escape(w), lambda m: "*" * len(m.group()), s,
                       flags=re.IGNORECASE)
        return s


class Pipeline(TextFormatter):
    """Послідовно застосовує список форматувальників."""

    def __init__(self, formatters=()):
        self.formatters = list(formatters)

    def add(self, formatter: TextFormatter) -> "Pipeline":
        """Додає форматувальник у кінець конвеєра."""
        self.formatters.append(formatter)
        return self

    def format(self, s):
        if not isinstance(s, str):
            raise TypeError("Очікується рядок")
        for f in self.formatters:
            s = f.format(s)
        return s


if __name__ == "__main__":
    p = Pipeline([TrimFormatter(), CensorFormatter(["bad"]),
                  UpperFormatter(), ReverseFormatter()])
    print(p.format("   this is BAD text  "))
