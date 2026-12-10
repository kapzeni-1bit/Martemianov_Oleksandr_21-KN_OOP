from ch05_inheritance.movers import Duck, Flyer, Mover, Swimmer, Walker


def test_duck_move_collects_all():
    assert Duck().move() == ["летить", "пливе", "іде"]


def test_mro_order():
    names = [c.__name__ for c in Duck.__mro__]
    assert names == ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]


def test_single_movers():
    assert Flyer().move() == ["летить"]
    assert Swimmer().move() == ["пливе"]
    assert Walker().move() == ["іде"]
    assert Mover().move() == []


def test_isinstance():
    d = Duck()
    assert isinstance(d, Flyer) and isinstance(d, Swimmer) and isinstance(d, Walker)
    assert not isinstance(Flyer(), Swimmer)
