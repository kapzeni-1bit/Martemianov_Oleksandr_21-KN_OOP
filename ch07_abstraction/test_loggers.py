import io
import pytest
from ch07_abstraction.loggers import (Logger, ListLogger, StreamLogger,
                                      NullLogger, OrderService)


def test_logger_abstract():
    with pytest.raises(TypeError):
        Logger()


def test_success_logged():
    lg = ListLogger()
    assert OrderService(lg).place("tea", 2)
    assert lg.records[0][0] == "INFO"


def test_error_logged():
    lg = ListLogger()
    with pytest.raises(ValueError):
        OrderService(lg).place("tea", 0)
    assert lg.records[0][0] == "ERROR"


def test_stream_logger():
    buf = io.StringIO()
    OrderService(StreamLogger(buf)).place("tea", 1)
    assert "[INFO]" in buf.getvalue()


def test_null_logger():
    assert OrderService(NullLogger()).place("tea", 1) is True
