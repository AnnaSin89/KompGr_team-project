from __future__ import annotations

from dataclasses import dataclass

from math3d.vectors import Vector3, Vector4


@dataclass
class Matrix3:
    data: list[list[float]]

    def __add__(self, other: Matrix3) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.__add__")

    def __sub__(self, other: Matrix3) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.__sub__")

    def __matmul__(self, other: Matrix3 | Vector3) -> Matrix3 | Vector3:
        raise NotImplementedError("Часть 2: Matrix3.__matmul__")

    def transpose(self) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.transpose")

    def inverse(self) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.inverse")

    @classmethod
    def identity(cls) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.identity")

    @classmethod
    def zero(cls) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.zero")

@dataclass
class Matrix4:
    data: list[list[float]]

    def __add__(self, other: Matrix4) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.__add__")

    def __sub__(self, other: Matrix4) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.__sub__")

    def __matmul__(self, other: Matrix4 | Vector4) -> Matrix4 | Vector4:
        raise NotImplementedError("Часть 2: Matrix4.__matmul__")

    def transpose(self) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.transpose")

    def inverse(self) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.inverse")

    @classmethod
    def identity(cls) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.identity")

    @classmethod
    def zero(cls) -> Matrix4:
        raise NotImplementedError("Часть 2: Matrix4.zero")
