"""Задача 11.7 (I): розділення «товстого» інтерфейсу Machine."""
from abc import ABC, abstractmethod


class Machine(ABC):
    """«Поганий» товстий інтерфейс: примушує всіх вміти все."""

    @abstractmethod
    def print_doc(self, doc: str) -> str: ...

    @abstractmethod
    def scan(self) -> str: ...

    @abstractmethod
    def fax(self, doc: str, number: str) -> str: ...


# ---- Вузькі інтерфейси ----
class Printer(ABC):
    @abstractmethod
    def print_doc(self, doc: str) -> str: ...


class Scanner(ABC):
    @abstractmethod
    def scan(self) -> str: ...


class FaxSender(ABC):
    @abstractmethod
    def fax(self, doc: str, number: str) -> str: ...


class OldPrinter(Printer):
    """Вміє лише друкувати — і не змушений реалізовувати зайве."""

    def print_doc(self, doc: str) -> str:
        if not doc:
            raise ValueError("Порожній документ")
        return f"OldPrinter: {doc}"


class MultiFunction(Printer, Scanner, FaxSender):
    def print_doc(self, doc: str) -> str:
        if not doc:
            raise ValueError("Порожній документ")
        return f"MFP print: {doc}"

    def scan(self) -> str:
        return "MFP scan: <image>"

    def fax(self, doc: str, number: str) -> str:
        if not doc:
            raise ValueError("Порожній документ")
        if not number or not number.replace("+", "").replace("-", "").isdigit():
            raise ValueError("Некоректний номер факсу")
        return f"MFP fax to {number}: {doc}"


def run_print_job(printer: Printer, doc: str = "test page") -> str:
    """Приймає лише те, що потрібно: Printer."""
    if not isinstance(printer, Printer):
        raise TypeError("Потрібен Printer")
    return printer.print_doc(doc)


if __name__ == "__main__":
    print(run_print_job(OldPrinter(), "звіт"))
    print(run_print_job(MultiFunction(), "звіт"))
    try:
        run_print_job(object())
    except TypeError as e:
        print("TypeError:", e)
