"""Optional FastAPI adapter. Install the api extra before calling create_app()."""
def create_app():
    """Create an HTTP API for typed engineering calculations."""
    try:
        from fastapi import FastAPI
        from pydantic import BaseModel,Field
    except ImportError as exc:
        raise ImportError("Install FastAPI support with: pip install 'Calpylus[api]'") from exc
    from .engineering import box_mesh,projectile_motion,dynamic_pressure,lift_force,drag_force

    app=FastAPI(title="CalPylus Engineering API",version="0.1.0",description="Engineering calculations using SI units.")

    class ProjectileInput(BaseModel):
        speed: float=Field(ge=0,description="m/s")
        angle_degrees: float
        gravity: float=Field(default=9.80665,gt=0,description="m/s²")
        initial_height: float=Field(default=0,ge=0,description="m")

    class AeroInput(BaseModel):
        density: float=Field(gt=0,description="kg/m³")
        speed: float=Field(ge=0,description="m/s")
        reference_area: float=Field(gt=0,description="m²")
        coefficient: float=Field(ge=0)

    class BoxInput(BaseModel):
        width: float=Field(gt=0)
        height: float=Field(gt=0)
        depth: float=Field(gt=0)

    @app.get("/health")
    def health(): return {"status":"ok","engine":"CalPylus"}

    @app.post("/v1/mechanics/projectile")
    def projectile(p:ProjectileInput):
        return projectile_motion(p.speed,p.angle_degrees,p.gravity,p.initial_height)

    @app.post("/v1/aerodynamics/dynamic-pressure")
    def pressure(p:AeroInput): return {"dynamic_pressure_pa":dynamic_pressure(p.density,p.speed)}

    @app.post("/v1/aerodynamics/lift")
    def lift(p:AeroInput): return {"lift_newtons":lift_force(p.density,p.speed,p.reference_area,p.coefficient)}

    @app.post("/v1/aerodynamics/drag")
    def drag(p:AeroInput): return {"drag_newtons":drag_force(p.density,p.speed,p.reference_area,p.coefficient)}

    @app.post("/v1/geometry/box")
    def box(p:BoxInput): return box_mesh(p.width,p.height,p.depth).to_dict()

    return app
