"""Тести для cinema.py та cinema_flow.py."""
import pytest

from ch12_grasp.cinema import (BookingRepository, SeatNotFoundError,
                               SeatTakenError, Session, Standard, Vip)
from ch12_grasp.cinema_flow import BookingController


def make():
    s = Session("Дюна", 100, {"A1": Standard(), "V1": Vip()})
    repo = BookingRepository()
    return BookingController(s, repo), s, repo


def test_book_ok_and_prices():
    ctrl, _, repo = make()
    assert ctrl.book("A1") == {"ok": True, "seat": "A1", "price": 100}
    assert ctrl.book("V1")["price"] == 200
    assert repo.revenue() == 300 and len(repo.all()) == 2


def test_taken_and_missing_become_responses():
    ctrl, _, repo = make()
    ctrl.book("A1")
    r1 = ctrl.book("A1")
    r2 = ctrl.book("Z9")
    assert r1["ok"] is False and "taken" in r1["error"]
    assert r2["ok"] is False and "exist" in r2["error"]
    assert len(repo.all()) == 1


def test_session_raises_domain_errors():
    _, s, _ = make()
    s.reserve("A1")
    with pytest.raises(SeatTakenError):
        s.reserve("A1")
    with pytest.raises(SeatNotFoundError):
        s.reserve("Q")
    with pytest.raises(ValueError):
        Session("x", -1, {})
