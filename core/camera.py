from dataclasses import dataclass, field
from math import pi

from math3d.vectors import Vector3


@dataclass
class Camera:
    id: int
    name: str = "Camera 1"
    position: Vector3 = field(default_factory=lambda: Vector3(0.0, 0.0, -5.0))
    target: Vector3 = field(default_factory=lambda: Vector3(0.0, 0.0, 0.0))
    up: Vector3 = field(default_factory=lambda: Vector3(0.0, 1.0, 0.0))
    fov: float = pi / 4
    near: float = 0.1
    far: float = 1000.0
