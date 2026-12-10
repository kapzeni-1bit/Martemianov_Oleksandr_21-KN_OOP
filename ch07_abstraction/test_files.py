import pytest
from ch07_abstraction.files import Readable, Writable, MemoryFile, ReadOnlyFile, copy


def test_interfaces_abstract():
    with pytest.raises(TypeError):
        Readable()
    with pytest.raises(TypeError):
        Writable()


def test_copy():
    src, dst = MemoryFile("abc"), MemoryFile()
    assert copy(src, dst) == 3
    assert dst.read() == "abc"


def test_copy_from_readonly_and_empty():
    dst = MemoryFile()
    assert copy(ReadOnlyFile(""), dst) == 0
    assert dst.read() == ""


def test_type_errors():
    with pytest.raises(TypeError):
        copy(MemoryFile("a"), ReadOnlyFile())
    with pytest.raises(TypeError):
        copy("text", MemoryFile())
    assert not isinstance(ReadOnlyFile(), Writable)
