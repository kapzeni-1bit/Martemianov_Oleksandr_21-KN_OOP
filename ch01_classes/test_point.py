from ch01_classes.point import Point


def test_distance():
    assert Point(0, 0).distance_to(Point(3, 4)) == 5
    assert Point(1, 1).distance_to(Point(1, 1)) == 0


def test_move_and_independence():
    a, b = Point(1, 1), Point(1, 1)
    a.move(2, -1)
    assert (a.x, a.y) == (3, 0)
    assert (b.x, b.y) == (1, 1)


def test_is_origin():
    assert Point().is_origin()
    p = Point(1, 0)
    assert not p.is_origin()
    p.move(-1, 0)
    assert p.is_origin()
