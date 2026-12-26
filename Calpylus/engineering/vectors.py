"""Dependency-free 3D vector mathematics."""
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Vector3:
    x: float
    y: float
    z: float

    def __post_init__(self):
        if not all(math.isfinite(float(v)) for v in (self.x,self.y,self.z)):
            raise ValueError("Vector components must be finite.")
        for key in ("x","y","z"):
            object.__setattr__(self,key,float(getattr(self,key)))

    def __add__(self, other):
        self._check(other)
        return Vector3(self.x+other.x,self.y+other.y,self.z+other.z)

    def __sub__(self, other):
        self._check(other)
        return Vector3(self.x-other.x,self.y-other.y,self.z-other.z)

    def __mul__(self, scalar):
        if not isinstance(scalar,(int,float)): return NotImplemented
        return Vector3(self.x*scalar,self.y*scalar,self.z*scalar)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        if not isinstance(scalar,(int,float)) or scalar == 0:
            raise ValueError("Divisor must be a non-zero scalar.")
        return Vector3(self.x/scalar,self.y/scalar,self.z/scalar)

    def dot(self, other):
        self._check(other)
        return self.x*other.x+self.y*other.y+self.z*other.z

    def cross(self, other):
        self._check(other)
        return Vector3(self.y*other.z-self.z*other.y,self.z*other.x-self.x*other.z,self.x*other.y-self.y*other.x)

    @property
    def magnitude(self):
        return math.sqrt(self.dot(self))

    def normalized(self):
        if self.magnitude == 0: raise ValueError("Zero vector cannot be normalized.")
        return self/self.magnitude

    @staticmethod
    def _check(value):
        if not isinstance(value,Vector3): raise TypeError("Expected Vector3.")
