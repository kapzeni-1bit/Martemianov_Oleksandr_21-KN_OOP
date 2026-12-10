"""Задача 2.4: клас MathUtils (лише статичні методи)."""


def _check_int(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("очікується ціле число")


class MathUtils:
    """Набір математичних функцій. Об'єкти створювати не потрібно."""

    @staticmethod
    def gcd(a, b):
        """Найбільший спільний дільник (за модулем). gcd(0, 0) == 0."""
        _check_int(a)
        _check_int(b)
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def is_prime(n):
        """True, якщо n — просте число."""
        _check_int(n)
        if n < 2:
            return False
        i = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += 1
        return True

    @staticmethod
    def factorial(n):
        """n! для n >= 0.

        :raises ValueError: якщо n від'ємне
        """
        _check_int(n)
        if n < 0:
            raise ValueError("факторіал від'ємного числа не визначений")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    @staticmethod
    def fibonacci(n):
        """n-е число Фібоначчі (F0=0, F1=1).

        :raises ValueError: якщо n від'ємне
        """
        _check_int(n)
        if n < 0:
            raise ValueError("індекс не може бути від'ємним")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a


if __name__ == "__main__":
    print(MathUtils.gcd(48, 18))
    print(MathUtils.is_prime(17), MathUtils.is_prime(18))
    print(MathUtils.factorial(5))
    print([MathUtils.fibonacci(i) for i in range(10)])
