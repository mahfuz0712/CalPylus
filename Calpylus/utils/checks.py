import math
import numbers

import sympy as s


def is_finite(value):
    """Return whether *value* is a known finite real number.

    Unknown symbolic values are not considered finite because SymPy cannot
    prove their finiteness.
    """
    if isinstance(value, numbers.Integral):
        return True

    if isinstance(value, numbers.Real):
        try:
            return math.isfinite(value)
        except (OverflowError, TypeError, ValueError):
            return False

    if isinstance(value, s.Basic):
        return (
            value.is_real is True
            and value.is_finite is True
            and not value.has(s.zoo, s.nan)
        )

    return False
