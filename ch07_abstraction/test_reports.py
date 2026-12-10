import pytest
from ch07_abstraction.reports import Report, SalesReport, InventoryReport


def test_report_abstract():
    with pytest.raises(TypeError):
        Report()


def test_sales_report():
    out = SalesReport({"a": 10, "b": 5}).build().split("\n")
    assert out[1:3] == ["a: 10", "b: 5"]
    assert out[-1] == "Разом: 15"


def test_sales_empty_and_negative():
    assert SalesReport({}).build().endswith("Разом: 0")
    with pytest.raises(ValueError):
        SalesReport({"a": -1})


def test_inventory_default_footer():
    out = InventoryReport([("x", 2)]).build()
    assert "x: 2 шт." in out
    assert out.endswith("--- кінець звіту ---")
