import math

import pytest
import sympy as sp

from Calpylus import is_finite


@pytest.mark.parametrize("value", [0, 1, -7, 1.25, -3.5, 10 ** 1000])
def test_accepts_finite_real_numbers(value):
    assert is_finite(value) is True


@pytest.mark.parametrize(
    "value",
    [float("nan"), float("inf"), float("-inf")],
)
def test_rejects_non_finite_floats(value):
    assert is_finite(value) is False


@pytest.mark.parametrize(
    "value",
    [sp.Integer(4), sp.Rational(2, 3), sp.Float("1.5")],
)
def test_accepts_finite_sympy_numbers(value):
    assert is_finite(value) is True


@pytest.mark.parametrize(
    "value",
    [sp.nan, sp.oo, -sp.oo, sp.zoo, sp.Symbol("x", real=True)],
)
def test_rejects_non_finite_or_unproven_symbolic_values(value):
    assert is_finite(value) is False


@pytest.mark.parametrize("value", [None, "1.5", object()])
def test_rejects_non_numeric_values(value):
    assert is_finite(value) is False
