"""Задача 6.9: один набір елементів — різні формати виводу (патерн Visitor)."""
from abc import ABC, abstractmethod


class Element(ABC):
    """Елемент документа; сам обирає, який метод рендерера викликати."""

    @abstractmethod
    def accept(self, doc: "Document") -> str:
        """Передає себе рендереру."""


class Heading(Element):
    """Заголовок рівня 1..6."""

    def __init__(self, text: str, level: int = 1):
        if not 1 <= level <= 6:
            raise ValueError("Рівень заголовка 1..6")
        self.text, self.level = text, level

    def accept(self, doc):
        return doc.heading(self.text, self.level)


class Paragraph(Element):
    """Абзац."""

    def __init__(self, text: str):
        self.text = text

    def accept(self, doc):
        return doc.paragraph(self.text)


class ItemList(Element):
    """Маркований список."""

    def __init__(self, items):
        self.items = list(items)

    def accept(self, doc):
        return doc.bullet_list(self.items)


class Document(ABC):
    """Базовий рендерер: render(elements) -> str."""

    def render(self, elements) -> str:
        """Рендерить усі елементи; об'єкт без accept -> TypeError."""
        parts = []
        for e in elements:
            accept = getattr(e, "accept", None)
            if not callable(accept):
                raise TypeError(f"Непідтримуваний елемент: {e!r}")
            parts.append(accept(self))
        return "\n".join(parts)

    @abstractmethod
    def heading(self, text, level): ...

    @abstractmethod
    def paragraph(self, text): ...

    @abstractmethod
    def bullet_list(self, items): ...


class PlainText(Document):
    """Простий текст."""

    def heading(self, text, level):
        return text.upper()

    def paragraph(self, text):
        return text

    def bullet_list(self, items):
        return "\n".join(f"- {i}" for i in items)


class Markdown(Document):
    """Markdown."""

    def heading(self, text, level):
        return f"{'#' * level} {text}"

    def paragraph(self, text):
        return text

    def bullet_list(self, items):
        return "\n".join(f"* {i}" for i in items)


class Html(Document):
    """HTML."""

    def heading(self, text, level):
        return f"<h{level}>{text}</h{level}>"

    def paragraph(self, text):
        return f"<p>{text}</p>"

    def bullet_list(self, items):
        return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


if __name__ == "__main__":
    els = [Heading("Звіт"), Paragraph("Вступ."), ItemList(["раз", "два"])]
    for d in (PlainText(), Markdown(), Html()):
        print(f"--- {type(d).__name__} ---")
        print(d.render(els))
