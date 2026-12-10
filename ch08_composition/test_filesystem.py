import pytest
from ch08_composition.filesystem import File, Folder


def tree():
    root, d = Folder("root"), Folder("dir")
    root.add(d)
    d.add(File("a.txt", 10))
    d.add(File("b.txt", 20))
    root.add(File("c.txt", 5))
    return root


def test_total_and_count():
    r = tree()
    assert r.total_size() == 35 and r.count_files() == 3


def test_find_paths():
    r = tree()
    assert r.find("a.txt") == "root/dir/a.txt"
    assert r.find("c.txt") == "root/c.txt"
    assert r.find("zzz") is None


def test_empty_folder():
    f = Folder("e")
    assert f.total_size() == 0 and f.count_files() == 0 and f.find("x") is None


def test_cycle_rejected():
    a, b = Folder("a"), Folder("b")
    a.add(b)
    with pytest.raises(ValueError):
        b.add(a)
    with pytest.raises(ValueError):
        a.add(a)


def test_duplicate_and_invalid():
    f = Folder("f")
    f.add(File("x", 1))
    with pytest.raises(ValueError):
        f.add(File("x", 2))
    with pytest.raises(TypeError):
        f.add("x")
    with pytest.raises(ValueError):
        File("y", -1)
