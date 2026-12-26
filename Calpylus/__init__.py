# Expose core symbolic mathematics and engineering components.
from .core.symbols import x, y, z, pi, E, c
from .core.simplifier import simplify_expr
from .core.domain import find_domain
from .core.derivative import derivative
from .core.graphing import plot_2D, plot_3D
from .core.range_finder import find_range
from .core.integrals import definite_integral, indefinite_integral
from .core.limits import compute_limit
from .core.series import taylor_series
from .core.multivariable import gradient, partial_derivative
from .utils.checks import is_finite
from .utils.numerics import sample_points, fallback_points
from .utils.extrema import find_extrema
from .engineering import (
    Vector3, Mesh3D, box_mesh, sphere_mesh, projectile_motion,
    constant_acceleration, kinetic_energy, gravitational_potential_energy,
    centripetal_acceleration, dynamic_pressure, lift_force, drag_force,
)

__all__ = [
    "x", "y", "z", "pi", "E", "c", "simplify_expr", "find_domain",
    "derivative", "plot_2D", "plot_3D", "find_range", "definite_integral",
    "indefinite_integral", "compute_limit", "taylor_series", "gradient",
    "partial_derivative", "is_finite", "sample_points", "fallback_points",
    "find_extrema", "Vector3", "Mesh3D", "box_mesh", "sphere_mesh",
    "projectile_motion", "constant_acceleration", "kinetic_energy",
    "gravitational_potential_energy", "centripetal_acceleration",
    "dynamic_pressure", "lift_force", "drag_force",
]
