import pytest

from ch13_patterns.adapters import (
    Logger, LegacySensor, LoggerAdapter, OldLogger, SensorAdapter,
    TemperatureSensor, report,
)


def test_sensor_conversion():
    assert SensorAdapter(LegacySensor(212)).celsius() == pytest.approx(100)
    assert SensorAdapter(LegacySensor(32)).celsius() == pytest.approx(0)
    assert SensorAdapter(LegacySensor(-40)).celsius() == pytest.approx(-40)


def test_logger_adapter():
    old = OldLogger()
    LoggerAdapter(old).log("hi")
    LoggerAdapter(old, "ERROR").log("bad")
    assert old.lines == ["[INFO] hi", "[ERROR] bad"]


def test_invalid_inputs():
    with pytest.raises(TypeError):
        SensorAdapter(object())
    with pytest.raises(TypeError):
        LoggerAdapter(object())
    with pytest.raises(TypeError):
        LoggerAdapter(OldLogger()).log(123)


def test_client_depends_on_abstractions_and_extension():
    class FakeSensor(TemperatureSensor):
        def celsius(self):
            return 21.0

    class ListLogger(Logger):
        def __init__(self):
            self.msgs = []

        def log(self, msg):
            self.msgs.append(msg)

    lg = ListLogger()
    report(FakeSensor(), lg)
    assert lg.msgs == ["temp=21.0C"]
    old = OldLogger()
    report(SensorAdapter(LegacySensor(68)), LoggerAdapter(old))
    assert old.lines == ["[INFO] temp=20.0C"]
