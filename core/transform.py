from dataclasses import dataclass, field

from math3d.vectors import Vector3


@dataclass
class Transform:
    translation: Vector3 = field(default_factory=lambda: Vector3(0.0, 0.0, 0.0))
    rotation: Vector3 = field(default_factory=lambda: Vector3(0.0, 0.0, 0.0))
    scale: Vector3 = field(default_factory=lambda: Vector3(1.0, 1.0, 1.0))
