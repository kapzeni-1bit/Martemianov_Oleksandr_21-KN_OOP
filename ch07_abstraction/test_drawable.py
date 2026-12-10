from ch07_abstraction.drawable import Drawable, Circle, Label, render_all


def test_not_inheriting():
    assert Drawable not in Circle.__mro__
    assert isinstance(Circle(), Drawable)


def test_render_all():
    assert render_all([Circle(), Label("a")]) == ["()", "[a]"]


def test_skips_non_drawable():
    assert render_all([1, "x", None, Label("b")]) == ["[b]"]


def test_empty():
    assert render_all([]) == []
