from __future__ import annotations
from dataclasses import dataclass
from math import sqrt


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
        return sqrt(self.x ** 2 + self.y ** 2)

    def normalized(self) -> Vector2:
        length = self.length()
        if length == 0:
            raise ValueError("Нельзя нормализовать нулевой вектор")
        return self / length

    def dot(self, other: Vector2) -> float:
        return self.x * other.x + self.y * other.y


@dataclass
class Vector3:
    x: float
    y: float
    z: float

    def __add__(self, other: Vector3) -> Vector3:
        return Vector3(
            self.x + other.x,
            self.y + other.y,
            self.z + other.z
        )

    def __sub__(self, other: Vector3) -> Vector3:
        return Vector3(
            self.x - other.x,
            self.y - other.y,
            self.z - other.z
        )

    def __mul__(self, scalar: float) -> Vector3:
        return Vector3(
            self.x * scalar,
            self.y * scalar,
            self.z * scalar
        )

    def __truediv__(self, scalar: float) -> Vector3:
        if scalar == 0:
            raise ZeroDivisionError("Деление на ноль")
        return Vector3(
            self.x / scalar,
            self.y / scalar,
            self.z / scalar
        )

    def length(self) -> float:
        return sqrt(self.x ** 2 + self.y ** 2 + self.z ** 2)

    def normalized(self) -> Vector3:
        length = self.length()
        if length == 0:
            raise ValueError("Нельзя нормализовать нулевой вектор")
        return self / length

    def dot(self, other: Vector3) -> float:
        return (
            self.x * other.x
            + self.y * other.y
            + self.z * other.z
        )

    def cross(self, other: Vector3) -> Vector3:
        return Vector3(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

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
