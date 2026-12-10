"""Тести для chat.py."""
import pytest

from ch12_grasp.chat import ChatRoom, ChatUser


def setup():
    room = ChatRoom()
    a, b, c = ChatUser("a"), ChatUser("b"), ChatUser("c")
    for u in (a, b, c):
        room.join(u)
    return room, a, b, c


def test_broadcast_excludes_sender():
    _, a, b, c = setup()
    a.say("hi")
    assert a.inbox() == ()
    assert b.inbox() == ("a: hi",) == c.inbox()


def test_leave_stops_messages():
    room, a, b, c = setup()
    room.leave(b)
    a.say("hi")
    assert b.inbox() == ()
    assert c.inbox() == ("a: hi",)


def test_errors():
    room, a, b, _ = setup()
    room.leave(b)
    with pytest.raises(RuntimeError):
        b.say("x")
    with pytest.raises(ValueError):
        room.join(a)
    with pytest.raises(ValueError):
        room.leave(b)
