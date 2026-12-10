"""Задача 8.2: Computer складається з CPU, RAM, Disk."""


class Part:
    """Базова частина комп'ютера: назва, характеристика, ціна (незмінна)."""

    def __init__(self, name, spec, price):
        if not isinstance(name, str) or not name:
            raise ValueError("name must be a non-empty string")
        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ValueError("price must be a non-negative number")
        self._name = name
        self._spec = spec
        self._price = price

    @property
    def name(self):
        return self._name

    @property
    def spec(self):
        return self._spec

    @property
    def price(self):
        return self._price

    def __str__(self):
        return f"{type(self).__name__}: {self._name} ({self._spec}) - {self._price}"


class CPU(Part):
    pass


class RAM(Part):
    pass


class Disk(Part):
    pass


class Computer:
    """Комп'ютер. Зв'язок: КОМПОЗИЦІЯ — Computer сам створює CPU, RAM, Disk
    із кортежів (назва, характеристика, ціна) і не віддає їх назовні."""

    def __init__(self, cpu, ram, disk):
        self.__parts = (CPU(*cpu), RAM(*ram), Disk(*disk))

    def total_price(self):
        return sum(p.price for p in self.__parts)

    def spec(self):
        lines = [str(p) for p in self.__parts]
        lines.append(f"Total: {self.total_price()}")
        return "\n".join(lines)


if __name__ == "__main__":
    pc = Computer(("Ryzen 5", "6 cores", 200), ("Kingston", "16GB", 60), ("Samsung", "1TB", 90))
    print(pc.spec())
