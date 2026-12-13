from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Vector2:
    x: float
    y: float

    def __add__(self, other: Vector2) -> Vector2:
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector2) -> Vector2:
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float) -> Vector2:
        return Vector2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar: float) -> Vector2:
        if scalar == 0:
            raise ZeroDivisionError("Деление на ноль")
        return Vector2(self.x / scalar, self.y / scalar)

    def length(self) -> float:
        raise NotImplementedError("Часть 2: Vector2.length")

    def normalized(self) -> Vector2:
        raise NotImplementedError("Часть 2: Vector2.normalized")

    def dot(self, other: Vector2) -> float:
        raise NotImplementedError("Часть 2: Vector2.dot")

@dataclass
class Vector3:
    x: float
    y: float
    z: float

    def __add__(self, other: Vector3) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.__add__")

    def __sub__(self, other: Vector3) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.__sub__")

    def __mul__(self, scalar: float) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.__mul__")

    def __truediv__(self, scalar: float) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.__truediv__")

    def length(self) -> float:
        raise NotImplementedError("Часть 2: Vector3.length")

    def normalized(self) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.normalized")

    def dot(self, other: Vector3) -> float:
        raise NotImplementedError("Часть 2: Vector3.dot")

    def cross(self, other: Vector3) -> Vector3:
        raise NotImplementedError("Часть 2: Vector3.cross")

@dataclass
class Vector4:
    x: float
    y: float
    z: float
    w: float

    def __add__(self, other: Vector4) -> Vector4:
        raise NotImplementedError("Часть 2: Vector4.__add__")

    def __sub__(self, other: Vector4) -> Vector4:
        raise NotImplementedError("Часть 2: Vector4.__sub__")

    def __mul__(self, scalar: float) -> Vector4:
        raise NotImplementedError("Часть 2: Vector4.__mul__")

    def __truediv__(self, scalar: float) -> Vector4:
        raise NotImplementedError("Часть 2: Vector4.__truediv__")

    def length(self) -> float:
        raise NotImplementedError("Часть 2: Vector4.length")

    def normalized(self) -> Vector4:
        raise NotImplementedError("Часть 2: Vector4.normalized")

    def dot(self, other: Vector4) -> float:
        raise NotImplementedError("Часть 2: Vector4.dot")
