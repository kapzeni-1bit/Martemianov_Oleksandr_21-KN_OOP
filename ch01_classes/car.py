class Car:
    """Автомобіль: марка, місткість бака, рівень пального, витрата на 100 км."""

    def __init__(self, brand: str, tank_capacity: float,
                 consumption: float, fuel: float = 0) -> None:
        if tank_capacity <= 0 or consumption <= 0:
            raise ValueError("Місткість і витрата мають бути додатними")
        if not 0 <= fuel <= tank_capacity:
            raise ValueError("Некоректний рівень пального")
        self.brand = brand
        self.tank_capacity = tank_capacity
        self.consumption = consumption
        self.fuel = fuel

    def refuel(self, l: float) -> None:
        """Заправити l літрів (не більше, ніж вміщує бак)."""
        if l < 0:
            raise ValueError("Кількість пального не може бути від'ємною")
        self.fuel = min(self.tank_capacity, self.fuel + l)

    def range_left(self) -> float:
        """Запас ходу в км."""
        return self.fuel / self.consumption * 100

    def drive(self, km: float) -> float:
        """Проїхати km; повертає фактично пройдену відстань."""
        if km < 0:
            raise ValueError("Відстань не може бути від'ємною")
        actual = min(km, self.range_left())
        self.fuel -= actual * self.consumption / 100
        if self.fuel < 1e-9:
            self.fuel = 0
        return actual


if __name__ == "__main__":
    a, b = Car("Toyota", 50, 8, 10), Car("Skoda", 40, 6)
    print(a.drive(500), a.range_left(), b.range_left())
