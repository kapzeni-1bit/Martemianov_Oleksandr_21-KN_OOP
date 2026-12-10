from ch06_polymorphism.duck_typing import Duck, Robot, Person, Quoter, chorus


def test_chorus_collects():
    assert chorus([Duck(), Robot(), Person("Ія")]) == ["Кря!", "Біп-буп.", "Я Ія."]


def test_chorus_skips_objects_without_quote():
    assert chorus([Duck(), 42, "x", None, object()]) == ["Кря!"]


def test_chorus_empty():
    assert chorus([]) == []


def test_non_callable_quote_skipped():
    class Weird:
        quote = "not callable"
    assert chorus([Weird()]) == []


def test_protocol():
    assert isinstance(Robot(), Quoter)
    assert not isinstance(5, Quoter)
