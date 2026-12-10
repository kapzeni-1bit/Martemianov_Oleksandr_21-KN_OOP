import pytest

from ch09_exceptions.transaction import Database, Transaction


def test_commit_on_success():
    db = Database({"a": 1})
    with Transaction(db):
        db.data["b"] = 2
    assert db.data == {"a": 1, "b": 2}


def test_rollback_on_error_and_not_suppressed():
    db = Database({"a": 1})
    with pytest.raises(RuntimeError):
        with Transaction(db):
            db.data["b"] = 2
            del db.data["a"]
            raise RuntimeError("збій")
    assert db.data == {"a": 1}


def test_rollback_nested_values():
    db = Database({"list": [1, 2]})
    with pytest.raises(ValueError):
        with Transaction(db) as d:
            d.data["list"].append(3)
            raise ValueError
    assert db.data == {"list": [1, 2]}


def test_empty_db():
    db = Database()
    with pytest.raises(KeyError):
        with Transaction(db):
            db.data["x"] = 1
            raise KeyError("x")
    assert db.data == {}
