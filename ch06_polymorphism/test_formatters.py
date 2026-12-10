import pytest
from ch06_polymorphism.formatters import (UpperFormatter, ReverseFormatter,
                                          TrimFormatter, CensorFormatter, Pipeline)


def test_single_formatters():
    assert UpperFormatter().format("ab") == "AB"
    assert ReverseFormatter().format("abc") == "cba"
    assert TrimFormatter().format("  a ") == "a"


def test_censor_case_insensitive():
    assert CensorFormatter(["bad"]).format("Bad and BAD") == "*** and ***"


def test_pipeline_order():
    p = Pipeline([TrimFormatter(), UpperFormatter(), ReverseFormatter()])
    assert p.format("  abc ") == "CBA"


def test_empty_pipeline_and_empty_string():
    assert Pipeline().format("x") == "x"
    assert Pipeline([UpperFormatter()]).format("") == ""


def test_pipeline_invalid_input():
    with pytest.raises(TypeError):
        Pipeline([UpperFormatter()]).format(123)


def test_add_chain():
    assert Pipeline().add(UpperFormatter()).add(ReverseFormatter()).format("ab") == "BA"
