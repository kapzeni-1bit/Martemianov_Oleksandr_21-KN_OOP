"""Задача 4.8 — версія ПЗ."""
from functools import total_ordering


@total_ordering
class Version:
    def __init__(self, text):
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Версія має бути непорожнім рядком")
        parts = text.strip().split(".")
        for p in parts:
            if not p.isascii() or not p.isdigit():
                raise ValueError(f"Некоректний компонент версії: {p!r}")
        self.parts = tuple(int(p) for p in parts)

    def __str__(self):
        return ".".join(str(p) for p in self.parts)

    def __repr__(self):
        return f"Version({str(self)!r})"

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __hash__(self):
        return hash(self.parts)


if __name__ == "__main__":
    vs = [Version("1.2.10"), Version("1.2.9"), Version("1.10"), Version("1.2")]
    print([str(v) for v in sorted(vs)], Version("1.2.10") > Version("1.2.9"))
    print(repr(vs[0]))
