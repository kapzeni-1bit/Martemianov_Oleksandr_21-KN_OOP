"""Тести для invoices.py."""
import pytest

from ch12_grasp.invoices import Invoice, InvoiceRepository


def test_save_find():
    r = InvoiceRepository()
    r.save(Invoice(1, 100))
    assert r.find(1).amount() == 100
    assert r.find(2) is None


def test_resave_replaces():
    r = InvoiceRepository()
    r.save(Invoice(1, 100))
    r.save(Invoice(1, 30))
    r.save(Invoice(2, 20))
    assert r.total_amount() == 50


def test_empty_and_negative():
    assert InvoiceRepository().total_amount() == 0
    with pytest.raises(ValueError):
        Invoice(1, -5)
