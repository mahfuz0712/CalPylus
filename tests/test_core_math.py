import sympy as sp

from Calpylus import (
    compute_limit,
    definite_integral,
    derivative,
    gradient,
    indefinite_integral,
    partial_derivative,
    taylor_series,
    x,
    y,
)


def test_derivative():
    assert derivative("x**3 + 2*x") == 3 * x**2 + 2


def test_indefinite_integral():
    result = indefinite_integral("x**2")
    assert sp.diff(result, x) == x**2


def test_definite_integral():
    assert definite_integral("x", 0, 2) == 2


def test_limit():
    assert compute_limit("sin(x) / x", to=0) == 1


def test_partial_derivative():
    assert partial_derivative("x**2 * y", "x") == 2 * x * y


def test_gradient():
    assert gradient("x**2 + 3*y", "x y") == [2 * x, sp.Integer(3)]


def test_taylor_series():
    result = taylor_series("sin(x)", n=4)
    assert sp.expand(result) == x - x**3 / 6
