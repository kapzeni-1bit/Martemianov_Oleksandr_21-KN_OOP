class LightSwitch:
    """Вимикач: стан увімкнено/вимкнено та лічильник перемикань."""

    def __init__(self) -> None:
        self._on = False
        self._switches = 0

    def toggle(self) -> None:
        """Перемкнути стан."""
        self._on = not self._on
        self._switches += 1

    def is_on(self) -> bool:
        """Чи увімкнено."""
        return self._on

    def switches(self) -> int:
        """Кількість перемикань."""
        return self._switches


if __name__ == "__main__":
    a, b = LightSwitch(), LightSwitch()
    a.toggle()
    a.toggle()
    a.toggle()
    b.toggle()
    print(a.is_on(), a.switches(), b.is_on(), b.switches())
