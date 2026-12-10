import pytest
from ch06_polymorphism.notifiers import (EmailNotifier, SmsNotifier,
                                         PushNotifier, broadcast)


def test_sms_truncates():
    assert SmsNotifier().send("a", "x" * 50) == "SMS to a: " + "x" * 20


def test_broadcast_all_channels():
    res = broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()], "bob", "hi")
    assert res == ["EMAIL to bob: hi", "SMS to bob: hi", "PUSH to bob: hi"]


def test_broadcast_empty():
    assert broadcast([], "bob", "hi") == []


def test_invalid_input():
    with pytest.raises(ValueError):
        EmailNotifier().send("", "hi")
    with pytest.raises(TypeError):
        PushNotifier().send("bob", 123)


def test_sms_boundary():
    assert SmsNotifier().send("a", "y" * 20).endswith("y" * 20)
