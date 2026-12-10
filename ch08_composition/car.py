"""Задача 8.1: Car має Engine."""


class Engine:
    """Двигун. Зв'язок: частина композиції (існує лише всередині Car)."""

    def __init__(self, power):
        if not isinstance(power, (int, float)) or isinstance(power, bool) or power <= 0:
            raise ValueError("power must be a positive number")
        self._power = power
        self._running = False

    @property
    def power(self):
        return self._power

    @property
    def running(self):
        return self._running

    def start(self):
        self._running = True

    def stop(self):
        self._running = False


class Car:
    """Автомобіль. Зв'язок: КОМПОЗИЦІЯ — Car сам створює й володіє Engine;
    зовнішній код не отримує посилання на двигун."""

    def __init__(self, power):
        self.__engine = Engine(power)  # створює саме «ціле»
        self._mileage = 0

    @property
    def mileage(self):
        return self._mileage

    @property
    def engine_power(self):
        return self.__engine.power

    @property
    def engine_running(self):
        return self.__engine.running

    def start(self):
        self.__engine.start()

    def stop(self):
        self.__engine.stop()

    def drive(self, km):
        if not isinstance(km, (int, float)) or isinstance(km, bool) or km <= 0:
            raise ValueError("km must be a positive number")
        if not self.__engine.running:
            raise RuntimeError("engine is not running")
        self._mileage += km


if __name__ == "__main__":
    car = Car(150)
    car.start()
    car.drive(25)
    car.stop()
    print("Пробіг:", car.mileage, "двигун запущений:", car.engine_running)
