import pytest
from ch08_composition.notifier import FakeTransport, Notifier, SmtpTransport, Transport


def test_message_reaches_fake():
    t = FakeTransport()
    Notifier(t).notify("a@b.c", "hi")
    assert t.sent == (("a@b.c", "hi"),)


def test_multiple_messages():
    t = FakeTransport()
    n = Notifier(t)
    n.notify("a", "1")
    n.notify("b", "2")
    assert len(t.sent) == 2


def test_empty_message_raises():
    t = FakeTransport()
    with pytest.raises(ValueError):
        Notifier(t).notify("a", "")
    assert t.sent == ()


def test_wrong_transport():
    with pytest.raises(TypeError):
        Notifier(object())


def test_interface():
    assert issubclass(SmtpTransport, Transport) and issubclass(FakeTransport, Transport)
    with pytest.raises(TypeError):
        Transport()


def test_smtp_prints(capsys):
    Notifier(SmtpTransport()).notify("a", "m")
    assert "a" in capsys.readouterr().out
