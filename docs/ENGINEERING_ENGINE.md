# CalPylus Engineering Engine

CalPylus is a framework-independent Python computation engine. An optional FastAPI
adapter exposes selected typed calculations to React and other HTTP clients.

## Installation

Core: pip install Calpylus

API support: pip install "Calpylus[api]"

## Python example

    from Calpylus.engineering import Vector3, box_mesh, projectile_motion, lift_force

    velocity = Vector3(120, 0, 8)
    print(velocity.magnitude)
    flight = projectile_motion(speed=80, angle_degrees=35)
    lift = lift_force(1.225, 55, 16.2, 0.8)
    mesh = box_mesh(2, 1, 4)

## FastAPI integration

    from Calpylus.api import create_app
    app = create_app()

Run the application with Uvicorn, pointing it at the module that defines app.
Interactive documentation is available at /docs.

## Initial endpoints

- GET /health
- POST /v1/mechanics/projectile
- POST /v1/aerodynamics/dynamic-pressure
- POST /v1/aerodynamics/lift
- POST /v1/aerodynamics/drag
- POST /v1/geometry/box

All physical quantities use SI units. These are educational calculation primitives,
not validated flight-design or safety-critical analysis tools. Projectile motion
assumes constant gravity and no air resistance. Lift and drag use supplied
coefficients and do not solve airflow. Mesh output is geometry data, not a CAD
solid or manufacturing-ready model.
