from __future__ import annotations

from dataclasses import dataclass

from math3d.vectors import Vector3, Vector4


@dataclass
class Matrix3:
    data: list[list[float]]

    def __post_init__(self):
        if len(self.data) != 3:
            raise ValueError("Матрица должна иметь 3 строки")

        for row in self.data:
            if len(row) != 3:
                raise ValueError("Строка должна иметь 3 элемента")

            for value in row:
                if not isinstance(value, (int, float)):
                    raise ValueError("Элементы должны быть числами")

    def __add__(self, other: Matrix3) -> Matrix3:
        result = Matrix3.zero()

        for i in range(3):
            for j in range(3):
                result.data[i][j] = self.data[i][j] + other.data[i][j]

        return result

    def __sub__(self, other: Matrix3) -> Matrix3:
        result = Matrix3.zero()

        for i in range(3):
            for j in range(3):
                result.data[i][j] = self.data[i][j] - other.data[i][j]

        return result

    def __matmul__(self, other: Matrix3 | Vector3) -> Matrix3 | Vector3:
        raise NotImplementedError("Часть 2: Matrix3.__matmul__")

    def transpose(self) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.transpose")

    def inverse(self) -> Matrix3:
        raise NotImplementedError("Часть 2: Matrix3.inverse")

    @classmethod
    def identity(cls) -> Matrix3:
        return cls([
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])

    @classmethod
    def zero(cls) -> Matrix3:
        return cls([
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ])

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
