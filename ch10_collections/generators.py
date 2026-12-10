"""Задача 10.5: ледачі генератори."""
from itertools import islice


def chunks(seq, n):
    """Ділить послідовність на шматки довжини n (останній може бути коротшим)."""
    if n <= 0:
        raise ValueError("n має бути додатним")
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def windows(seq, k):
    """Ковзні вікна довжини k."""
    if k <= 0:
        raise ValueError("k має бути додатним")
    for i in range(len(seq) - k + 1):
        yield seq[i:i + k]


def take(iterable, n):
    """Бере перші n елементів будь-якого ітерованого об'єкта."""
    if n < 0:
        raise ValueError("n має бути невід'ємним")
    return islice(iterable, n)


def primes():
    """Нескінченний генератор простих чисел."""
    found = []
    candidate = 2
    while True:
        if all(candidate % p for p in found if p * p <= candidate):
            found.append(candidate)
            yield candidate
        candidate += 1


if __name__ == "__main__":
    print(list(chunks([1, 2, 3, 4, 5], 2)))
    print(list(windows([1, 2, 3, 4], 2)))
    print(list(take(primes(), 10)))
    g = chunks(range(3), 1)
    print(g)  # нічого не обчислено, доки не обійдемо
