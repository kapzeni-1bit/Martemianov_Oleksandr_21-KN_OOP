"""Тести до задачі 11.7."""
import pytest

from ch11_uml_solid.machines import (
    FaxSender,
    MultiFunction,
    OldPrinter,
    Printer,
    Scanner,
    run_print_job,
)


def test_old_printer_only_prints():
    p = OldPrinter()
    assert isinstance(p, Printer)
    assert not isinstance(p, Scanner)
    assert not isinstance(p, FaxSender)
    assert run_print_job(p, "doc") == "OldPrinter: doc"


def test_multifunction_does_everything():
    m = MultiFunction()
    assert isinstance(m, Printer) and isinstance(m, Scanner) and isinstance(m, FaxSender)
    assert run_print_job(m, "doc") == "MFP print: doc"
    assert m.scan() == "MFP scan: <image>"
    assert m.fax("doc", "+380-123") == "MFP fax to +380-123: doc"


def test_run_print_job_rejects_non_printer():
    with pytest.raises(TypeError):
        run_print_job(object())


def test_run_print_job_with_custom_printer():
    class FakePrinter(Printer):
        def __init__(self):
            self.jobs = []

        def print_doc(self, doc):
            self.jobs.append(doc)
            return "ok"

    fp = FakePrinter()
    assert run_print_job(fp, "x") == "ok"
    assert fp.jobs == ["x"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        OldPrinter().print_doc("")
    with pytest.raises(ValueError):
        MultiFunction().fax("doc", "abc")
    with pytest.raises(ValueError):
        MultiFunction().fax("", "123")


def test_interfaces_are_abstract():
    for cls in (Printer, Scanner, FaxSender):
        with pytest.raises(TypeError):
            cls()
