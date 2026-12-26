"""Elementary aerodynamic equations. Inputs use SI units."""
import math

def _validate(rho,speed,area=0.0,coefficient=0.0):
    if not all(math.isfinite(float(v)) for v in (rho,speed,area,coefficient)): raise ValueError("Inputs must be finite.")
    if rho<=0 or speed<0 or area<0 or coefficient<0: raise ValueError("density > 0; speed, area and coefficient >= 0 required.")

def dynamic_pressure(density,speed):
    """q = 0.5 rho V^2, in pascals."""
    _validate(density,speed)
    return 0.5*density*speed**2

def lift_force(density,speed,reference_area,lift_coefficient):
    """L = 0.5 rho V^2 S CL, in newtons."""
    _validate(density,speed,reference_area,lift_coefficient)
    return dynamic_pressure(density,speed)*reference_area*lift_coefficient

def drag_force(density,speed,reference_area,drag_coefficient):
    """D = 0.5 rho V^2 S CD, in newtons."""
    _validate(density,speed,reference_area,drag_coefficient)
    return dynamic_pressure(density,speed)*reference_area*drag_coefficient
