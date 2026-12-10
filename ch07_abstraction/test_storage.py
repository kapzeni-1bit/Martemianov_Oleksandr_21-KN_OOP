import pytest
from ch07_abstraction.storage import Storage, MemoryStorage, CountingStorage, backup


def test_storage_abstract():
    with pytest.raises(TypeError):
        Storage()


def test_memory_basic():
    s = MemoryStorage()
    s.save("a", 1)
    assert s.load("a") == 1 and s.keys() == ["a"]
    s.delete("a")
    assert s.keys() == []


def test_missing_key():
    s = MemoryStorage()
    with pytest.raises(KeyError):
        s.load("x")
    with pytest.raises(KeyError):
        s.delete("x")


def test_counting():
    c = CountingStorage(MemoryStorage())
    c.save("a", 1)
    c.load("a")
    c.keys()
    c.delete("a")
    assert c.counts == {"save": 1, "load": 1, "delete": 1, "keys": 1}
    assert c.total == 4


def test_backup():
    a, b = MemoryStorage(), CountingStorage(MemoryStorage())
    a.save("x", 1)
    a.save("y", 2)
    assert backup(a, b) == 2
    assert b.load("y") == 2
    assert backup(MemoryStorage(), b) == 0
