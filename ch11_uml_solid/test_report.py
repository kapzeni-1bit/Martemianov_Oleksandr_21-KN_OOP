"""Тести до задачі 11.4."""
import pytest

from ch11_uml_solid.report import (
    CsvFormatter,
    LegacyReport,
    ReportData,
    Saver,
    TextFormatter,
    make_report,
)
from ch11_uml_solid.report_savers import FileSaver, MemorySaver


def test_data_stats():
    d = ReportData([1, 2, 3, 4])
    assert d.sum() == 10
    assert d.avg() == 2.5


def test_behavior_preserved_vs_legacy():
    nums = [5, 10, 15]
    assert TextFormatter().format(ReportData(nums)) == LegacyReport(nums).to_text()


def test_text_and_csv_with_memory_saver():
    saver = MemorySaver()
    data = ReportData([2, 4])
    assert make_report(data, TextFormatter(), saver) == "sum=6, avg=3.0"
    assert make_report(data, CsvFormatter(), saver) == "sum,avg\n6,3.0"
    assert saver.saved == ["sum=6, avg=3.0", "sum,avg\n6,3.0"]


def test_extension_new_formatter_without_changes():
    class UpperFormatter(TextFormatter):
        def format(self, data):
            return super().format(data).upper()

    saver = MemorySaver()
    make_report(ReportData([1]), UpperFormatter(), saver)
    assert saver.saved == ["SUM=1, AVG=1.0"]


def test_empty_data_avg_raises_but_sum_is_zero():
    d = ReportData([])
    assert d.sum() == 0
    with pytest.raises(ValueError):
        d.avg()


def test_invalid_data():
    with pytest.raises(TypeError):
        ReportData([1, "x"])
    with pytest.raises(TypeError):
        ReportData([True])


def test_numbers_are_immutable_view():
    src = [1, 2]
    d = ReportData(src)
    src.append(99)
    assert d.numbers == (1, 2)


def test_file_saver(tmp_path):
    p = tmp_path / "r.txt"
    assert isinstance(FileSaver(p), Saver)
    FileSaver(p).save("abc")
    assert p.read_text(encoding="utf-8") == "abc"


def test_memory_saver_rejects_non_str():
    with pytest.raises(TypeError):
        MemorySaver().save(123)
