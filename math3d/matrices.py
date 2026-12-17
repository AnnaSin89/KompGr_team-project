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
        if isinstance(other, Vector3):
            values = [other.x, other.y, other.z]
            result = [0, 0, 0]

            for i in range(3):
                for j in range(3):
                    result[i] += self.data[i][j] * values[j]

            return Vector3(result[0], result[1], result[2])

        if isinstance(other, Matrix3):
            result = Matrix3.zero()

            for i in range(3):
                for j in range(3):
                    for k in range(3):
                        result.data[i][j] += (
                                self.data[i][k] * other.data[k][j]
                        )

            return result

        raise TypeError("Неподдерживаемый тип")

    def transpose(self) -> Matrix3:
        result = Matrix3.zero()

        for i in range(3):
            for j in range(3):
                result.data[i][j] = self.data[j][i]

        return result

    def inverse(self) -> Matrix3:
        a = [row.copy() for row in self.data]
        result = Matrix3.identity().data

        for i in range(3):
            pivot = max(range(i, 3), key=lambda k: abs(a[k][i]))

            if a[pivot][i] == 0:
                raise ValueError("Обратная матрица не существует")

            a[i], a[pivot] = a[pivot], a[i]
            result[i], result[pivot] = result[pivot], result[i]

            divisor = a[i][i]

            for j in range(3):
                a[i][j] /= divisor
                result[i][j] /= divisor

            for k in range(3):
                if k != i:
                    factor = a[k][i]

                    for j in range(3):
                        a[k][j] -= factor * a[i][j]
                        result[k][j] -= factor * result[i][j]

        return Matrix3(result)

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
