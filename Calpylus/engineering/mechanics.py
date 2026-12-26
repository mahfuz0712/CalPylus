"""Introductory classical mechanics equations in SI units."""
import math

def _finite(*values):
    if not all(math.isfinite(float(v)) for v in values): raise ValueError("Inputs must be finite.")

def constant_acceleration(position,velocity,acceleration,time):
    """Return position and velocity for 1D constant acceleration."""
    _finite(position,velocity,acceleration,time)
    if time<0: raise ValueError("time must be >= 0.")
    return {"position":position+velocity*time+0.5*acceleration*time**2,"velocity":velocity+acceleration*time}

def projectile_motion(speed,angle_degrees,gravity=9.80665,initial_height=0.0):
    """Ideal projectile model with constant gravity and no air resistance."""
    _finite(speed,angle_degrees,gravity,initial_height)
    if speed<0 or gravity<=0 or initial_height<0: raise ValueError("speed/height must be >= 0 and gravity > 0.")
    angle=math.radians(angle_degrees); vx=speed*math.cos(angle); vy=speed*math.sin(angle)
    flight=(vy+math.sqrt(vy**2+2*gravity*initial_height))/gravity
    peak=initial_height+max(0.0,vy)**2/(2*gravity)
    return {"flight_time":flight,"horizontal_range":vx*flight,"maximum_height":peak,"landing_horizontal_velocity":vx,"landing_vertical_velocity":vy-gravity*flight,"model":"ideal_projectile_no_air_resistance"}

def kinetic_energy(mass,speed):
    _finite(mass,speed)
    if mass<0: raise ValueError("mass must be >= 0.")
    return 0.5*mass*speed**2

def gravitational_potential_energy(mass,height,gravity=9.80665):
    _finite(mass,height,gravity)
    if mass<0 or gravity<=0: raise ValueError("mass must be >= 0 and gravity > 0.")
    return mass*gravity*height

def centripetal_acceleration(speed,radius):
    _finite(speed,radius)
    if radius<=0: raise ValueError("radius must be > 0.")
    return speed**2/radius
