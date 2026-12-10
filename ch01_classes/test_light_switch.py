from ch01_classes.light_switch import LightSwitch


def test_initial_state():
    s = LightSwitch()
    assert not s.is_on()
    assert s.switches() == 0


def test_toggle():
    s = LightSwitch()
    s.toggle()
    assert s.is_on()
    s.toggle()
    assert not s.is_on()
    assert s.switches() == 2


def test_independence():
    a, b = LightSwitch(), LightSwitch()
    a.toggle()
    assert a.is_on() and not b.is_on()
    assert b.switches() == 0
