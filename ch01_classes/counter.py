class Counter:
    """Лічильник, що починається з нуля і не опускається нижче 0."""

    def __init__(self) -> None:
        self._value = 0

    def increment(self) -> None:
        """Збільшити на 1."""
        self._value += 1

    def decrement(self) -> None:
        """Зменшити на 1 (не нижче 0)."""
        if self._value > 0:
            self._value -= 1

    def reset(self) -> None:
        """Скинути до нуля."""
        self._value = 0

    def value(self) -> int:
        """Поточне значення."""
        return self._value


if __name__ == "__main__":
    a, b = Counter(), Counter()
    a.increment()
    a.increment()
    b.decrement()
    print(a.value(), b.value())
