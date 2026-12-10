import pytest

from ch13_patterns.observer import AlertObserver, Observer, PriceLogger, Stock


def test_logger_records_history():
    s, log = Stock("X", 10), PriceLogger()
    s.attach(log)
    s.price = 11
    s.price = 12
    assert log.history == [("X", 11), ("X", 12)]


def test_alert_threshold_boundary():
    s, al = Stock("X", 10), AlertObserver(100)
    s.attach(al)
    s.price = 100  # межа — не перевищує
    assert al.alerts == []
    s.price = 101
    assert len(al.alerts) == 1


def test_detach_and_duplicate_attach():
    s, log = Stock("X", 1), PriceLogger()
    s.attach(log)
    s.attach(log)
    s.price = 2
    assert len(log.history) == 1
    s.detach(log)
    s.detach(log)  # повторне відписування безпечне
    s.price = 3
    assert len(log.history) == 1


def test_invalid_price_and_symbol():
    with pytest.raises(ValueError):
        Stock("X", -1)
    with pytest.raises(ValueError):
        Stock("", 1)
    s = Stock("X", 1)
    with pytest.raises(ValueError):
        s.price = "abc"


def test_new_observer_without_changing_stock():
    class Counter(Observer):
        n = 0

        def update(self, stock):
            self.n += 1

    s, c = Stock("X", 1), Counter()
    s.attach(c)
    s.price = 5
    assert c.n == 1
