class Rectangle:
    """Прямокутник із шириною та висотою (обидві мають бути додатними)."""

    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.width = width
        self.height = height

    def area(self) -> float:
        """Площа."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Периметр."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Чи є прямокутник квадратом."""
        return self.width == self.height


if __name__ == "__main__":
    r1, r2, r3 = Rectangle(2, 3), Rectangle(4, 4), Rectangle(1, 5)
    for r in (r1, r2, r3):
        print(r.area(), r.perimeter(), r.is_square())
