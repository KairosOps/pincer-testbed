"""Tests for calc.

Some tests are marked xfail — they document the seeded bugs that pincer's
worker should fix during the integration test. The test file is intentionally
incomplete; new tests should be added by the worker as part of each fix.
"""
import pytest

from src.calc import add, divide, mean, multiply, subtract


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 6) == 24
    assert multiply(0, 100) == 0


@pytest.mark.xfail(reason="Seeded issue #1: divide() should raise a specific error on /0")
def test_divide_by_zero_raises_value_error():
    with pytest.raises(ValueError):
        divide(10, 0)


@pytest.mark.xfail(reason="Seeded issue #2: mean() should raise ValueError on empty input")
def test_mean_of_empty_raises_value_error():
    with pytest.raises(ValueError):
        mean([])


def test_mean_basic():
    assert mean([1, 2, 3, 4, 5]) == 3.0
