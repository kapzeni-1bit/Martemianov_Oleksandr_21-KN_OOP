"""Задача 13.7 — патерн Observer."""

from abc import ABC, abstractmethod


class Observer(ABC):
    """Абстракція підписника."""

    @abstractmethod
    def update(self, stock: "Stock") -> None:
        """Викликається при зміні ціни."""


class Stock:
    """Subject: акція, що сповіщає підписників про зміну ціни."""

    def __init__(self, symbol, price):
        if not symbol:
            raise ValueError("symbol required")
        self.symbol = symbol
        self._observers = []
        self._price = self._check(price)

    @staticmethod
    def _check(price):
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("price must be a non-negative number")
        return price

    def attach(self, observer: Observer):
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer):
        if observer in self._observers:
            self._observers.remove(observer)

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = self._check(value)
        for obs in list(self._observers):
            obs.update(self)


class PriceLogger(Observer):
    """Пише історію цін."""

    def __init__(self):
        self.history = []

    def update(self, stock):
        self.history.append((stock.symbol, stock.price))


class AlertObserver(Observer):
    """Повідомляє, якщо ціна перевищує поріг."""

    def __init__(self, threshold):
        self.threshold = threshold
        self.alerts = []

    def update(self, stock):
        if stock.price > self.threshold:
            self.alerts.append(
                f"ALERT {stock.symbol}: {stock.price} > {self.threshold}")


if __name__ == "__main__":
    s = Stock("AAPL", 100)
    log, alert = PriceLogger(), AlertObserver(120)
    s.attach(log)
    s.attach(alert)
    s.price = 110
    s.price = 130
    s.detach(alert)
    s.price = 140
    print(log.history, alert.alerts)
