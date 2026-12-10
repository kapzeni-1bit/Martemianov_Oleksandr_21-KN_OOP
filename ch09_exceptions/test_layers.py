import pytest

from ch09_exceptions.layers import (
    BatchError, LayerError, NotFoundError, Repository, UserNotFoundError, UserService,
    process_all,
)


def test_repository_get_and_missing():
    repo = Repository({1: "a"})
    assert repo.get(1) == "a"
    with pytest.raises(NotFoundError) as info:
        repo.get(2)
    assert info.value.id == 2


def test_service_chains_exception():
    svc = UserService(Repository({1: "Аня"}))
    assert svc.get_user(1) == "Аня"
    with pytest.raises(UserNotFoundError) as info:
        svc.get_user(99)
    assert info.value.user_id == 99
    assert isinstance(info.value.__cause__, NotFoundError)
    assert info.value.__cause__.id == 99


def test_process_all_success():
    assert process_all([1, 2, 4], lambda x: 8 / x) == [8, 4, 2]
    assert process_all([], str) == []


def test_process_all_collects_errors():
    seen = []

    def fn(x):
        seen.append(x)
        return 10 / x

    with pytest.raises(BatchError) as info:
        process_all([1, 0, 2, 0], fn)
    assert seen == [1, 0, 2, 0]  # обробка не зупинилась на першій помилці
    assert [item for item, _ in info.value.errors] == [0, 0]
    assert all(isinstance(e, ZeroDivisionError) for _, e in info.value.errors)


def test_common_base():
    with pytest.raises(LayerError):
        Repository().get(1)
