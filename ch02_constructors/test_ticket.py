import pytest

from ch02_constructors.ticket import Ticket


@pytest.fixture(autouse=True)
def _reset():
    Ticket.reset()


def test_ids_increase():
    a, b, c = Ticket(), Ticket(), Ticket()
    assert (a.id, b.id, c.id) == (1, 2, 3)


def test_created_counter():
    assert Ticket.created() == 0
    Ticket("x")
    Ticket("y")
    assert Ticket.created() == 2


def test_ids_unique():
    ids = {Ticket().id for _ in range(50)}
    assert len(ids) == 50


def test_invalid_title():
    with pytest.raises(TypeError):
        Ticket(123)
    assert Ticket.created() == 0
