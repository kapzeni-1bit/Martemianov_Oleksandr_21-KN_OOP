import pytest

from ch09_exceptions.retry import RetryError, retry


def make_flaky(fail_times):
    state = {"calls": 0}

    def fn():
        state["calls"] += 1
        if state["calls"] <= fail_times:
            raise ConnectionError(f"збій {state['calls']}")
        return "ok"

    fn.state = state
    return fn


def test_success_first_try():
    fn = make_flaky(0)
    assert retry(fn, 3) == "ok"
    assert fn.state["calls"] == 1


def test_success_after_failures():
    fn = make_flaky(2)
    assert retry(fn, 3, (ConnectionError,)) == "ok"
    assert fn.state["calls"] == 3


def test_retry_error_collects_all():
    fn = make_flaky(10)
    with pytest.raises(RetryError) as info:
        retry(fn, 3, (ConnectionError,))
    assert len(info.value.errors) == 3
    assert all(isinstance(e, ConnectionError) for e in info.value.errors)
    assert fn.state["calls"] == 3


def test_unlisted_exception_propagates():
    with pytest.raises(ZeroDivisionError):
        retry(lambda: 1 / 0, 3, (ConnectionError,))


def test_invalid_attempts():
    with pytest.raises(ValueError):
        retry(lambda: 1, 0)
