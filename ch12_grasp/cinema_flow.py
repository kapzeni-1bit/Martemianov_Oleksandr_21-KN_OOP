"""Задача 12.10 — Кінотеатр: контролер бронювання."""

from ch12_grasp.cinema import (BookingRepository, SeatError, Session,
                               Standard, Vip)


class BookingController:
    """Controller: приймає запити, делегує моделі, перетворює
    помилки домену на відповіді `{"ok": False, "error": ...}`."""

    def __init__(self, session, repository):
        """Зберігає сеанс і репозиторій."""
        self._session = session
        self._repository = repository

    def book(self, seat):
        """Бронює місце; повертає словник-відповідь."""
        try:
            booking = self._session.reserve(seat)
        except SeatError as exc:
            return {"ok": False, "error": str(exc)}
        self._repository.save(booking)
        return {"ok": True, "seat": seat, "price": booking.price()}


if __name__ == "__main__":
    ctrl = BookingController(
        Session("Дюна", 100, {"A1": Standard(), "V1": Vip()}),
        BookingRepository())
    print(ctrl.book("V1"))
    print(ctrl.book("V1"))
    print(ctrl.book("Z9"))
