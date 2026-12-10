import math


class Point:
    """Точка на площині з координатами (x, y)."""

    def __init__(self, x: float = 0, y: float = 0) -> None:
        self.x = x
        self.y = y

    def distance_to(self, other: "Point") -> float:
        """Відстань до іншої точки."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float) -> None:
        """Зсунути точку на (dx, dy)."""
        self.x += dx
        self.y += dy

    def is_origin(self) -> bool:
        """Чи це початок координат."""
        return self.x == 0 and self.y == 0


if __name__ == "__main__":
    a, b, c = Point(), Point(3, 4), Point(1, 1)
    b.move(1, 1)
    print(a.is_origin(), b.x, b.y, c.x, c.y, a.distance_to(Point(3, 4)))
