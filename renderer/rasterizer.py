from dataclasses import dataclass

from math3d.vectors import Vector2, Vector3


@dataclass
class RasterVertex:
    position: Vector3
    uv: Vector2 | None
    normal: Vector3
    inv_w: float


# Внутренние методы растеризации определяет Аня.
