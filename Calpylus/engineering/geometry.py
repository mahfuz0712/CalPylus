"""Basic 3D mesh generation and transformations."""
from dataclasses import dataclass
import math
from .vectors import Vector3

@dataclass(frozen=True)
class Mesh3D:
    vertices: tuple
    faces: tuple

    def __post_init__(self):
        if not self.vertices or not self.faces: raise ValueError("Mesh cannot be empty.")
        for face in self.faces:
            if len(face)<3 or any(i<0 or i>=len(self.vertices) for i in face):
                raise ValueError("Invalid mesh face index.")

    def translated(self, offset):
        if not isinstance(offset,Vector3): raise TypeError("offset must be Vector3.")
        return Mesh3D(tuple(v+offset for v in self.vertices),self.faces)

    def scaled(self, factor):
        if not math.isfinite(float(factor)) or factor==0: raise ValueError("Scale must be finite and non-zero.")
        return Mesh3D(tuple(v*factor for v in self.vertices),self.faces)

    def to_dict(self):
        return {"vertices":[[v.x,v.y,v.z] for v in self.vertices],"faces":[list(f) for f in self.faces]}

def box_mesh(width=1.0,height=1.0,depth=1.0):
    """Create a centered box mesh; dimensions are metres."""
    if not all(math.isfinite(float(v)) and v>0 for v in (width,height,depth)):
        raise ValueError("Box dimensions must be positive and finite.")
    x,y,z=float(width)/2,float(height)/2,float(depth)/2
    vertices=tuple(Vector3(a,b,c) for a,b,c in [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)])
    faces=((0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0))
    return Mesh3D(vertices,faces)

def sphere_mesh(radius=1.0,segments=24,rings=12):
    """Create a UV sphere mesh; dimensions are metres."""
    if not math.isfinite(float(radius)) or radius<=0: raise ValueError("Radius must be positive and finite.")
    if not isinstance(segments,int) or segments<3: raise ValueError("segments must be an integer >= 3.")
    if not isinstance(rings,int) or rings<2: raise ValueError("rings must be an integer >= 2.")
    vertices=[]
    for ring in range(rings+1):
        theta=math.pi*ring/rings
        for segment in range(segments):
            phi=2*math.pi*segment/segments
            vertices.append(Vector3(radius*math.sin(theta)*math.cos(phi),radius*math.sin(theta)*math.sin(phi),radius*math.cos(theta)))
    faces=[]
    for ring in range(rings):
        for segment in range(segments):
            nxt=(segment+1)%segments
            a=ring*segments+segment; b=ring*segments+nxt
            c=(ring+1)*segments+nxt; d=(ring+1)*segments+segment
            faces.append((a,b,c,d))
    return Mesh3D(tuple(vertices),tuple(faces))
