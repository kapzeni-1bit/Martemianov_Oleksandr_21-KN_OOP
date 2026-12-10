import pytest
from ch05_inheritance.animal import Animal, Cat, Cow, Dog


def test_speak_and_intro_polymorphism():
    assert Dog("Рекс").intro() == "Рекс каже: Гав!"
    assert Cat("Мурка").intro() == "Мурка каже: Няв!"
    assert Cow("Зорька").intro() == "Зорька каже: Му-у!"


def test_isinstance():
    d = Dog("Рекс")
    assert isinstance(d, Dog) and isinstance(d, Animal)
    assert not isinstance(d, Cat)


def test_base_default_sound():
    assert Animal("Хтось").speak() == "..."


@pytest.mark.parametrize("bad", ["", "   ", None, 5])
def test_invalid_name(bad):
    with pytest.raises(ValueError):
        Dog(bad)
