import pytest
from ch06_polymorphism.documents import (Heading, Paragraph, ItemList,
                                         PlainText, Markdown, Html)

ELS = [Heading("Звіт", 2), Paragraph("Текст"), ItemList(["a", "b"])]


def test_plain():
    assert PlainText().render(ELS) == "ЗВІТ\nТекст\n- a\n- b"


def test_markdown():
    assert Markdown().render(ELS) == "## Звіт\nТекст\n* a\n* b"


def test_html():
    assert Html().render(ELS) == "<h2>Звіт</h2>\n<p>Текст</p>\n<ul><li>a</li><li>b</li></ul>"


def test_empty():
    assert Html().render([]) == ""


def test_invalid():
    with pytest.raises(ValueError):
        Heading("x", 7)
    with pytest.raises(TypeError):
        Markdown().render(["рядок"])
