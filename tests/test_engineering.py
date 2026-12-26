import math
import pytest
from Calpylus.engineering import Vector3,box_mesh,sphere_mesh,constant_acceleration,projectile_motion,kinetic_energy,dynamic_pressure,lift_force,drag_force

def test_vectors():
    a,b=Vector3(1,2,3),Vector3(2,0,1)
    assert a+b==Vector3(3,2,4)
    assert a.dot(b)==5
    assert a.cross(b)==Vector3(2,5,-4)
    assert a.magnitude==pytest.approx(math.sqrt(14))
    with pytest.raises(ValueError): Vector3(0,0,0).normalized()

def test_mesh_generation_and_transform():
    box=box_mesh(2,4,6)
    assert (len(box.vertices),len(box.faces))==(8,6)
    assert box.translated(Vector3(1,0,0)).vertices[0]==Vector3(0,-2,-3)
    sphere=sphere_mesh(2,segments=8,rings=4)
    assert (len(sphere.vertices),len(sphere.faces))==(40,32)

def test_mechanics():
    state=constant_acceleration(0,10,2,3)
    assert state["position"]==pytest.approx(39)
    assert state["velocity"]==pytest.approx(16)
    assert kinetic_energy(2,3)==pytest.approx(9)
    assert projectile_motion(10,45)["flight_time"]>0

def test_aerodynamics():
    assert dynamic_pressure(1.225,10)==pytest.approx(61.25)
    assert lift_force(1.225,10,2,0.5)==pytest.approx(61.25)
    assert drag_force(1.225,10,2,0.02)==pytest.approx(2.45)

def test_invalid_inputs():
    with pytest.raises(ValueError): projectile_motion(-1,30)
    with pytest.raises(ValueError): dynamic_pressure(0,10)
    with pytest.raises(ValueError): box_mesh(-1,1,1)
