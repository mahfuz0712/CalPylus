"""Engineering and scientific computing primitives."""
from .vectors import Vector3
from .geometry import Mesh3D, box_mesh, sphere_mesh
from .mechanics import projectile_motion, constant_acceleration, kinetic_energy, gravitational_potential_energy, centripetal_acceleration
from .aerodynamics import dynamic_pressure, lift_force, drag_force
__all__ = ["Vector3","Mesh3D","box_mesh","sphere_mesh","projectile_motion","constant_acceleration","kinetic_energy","gravitational_potential_energy","centripetal_acceleration","dynamic_pressure","lift_force","drag_force"]
