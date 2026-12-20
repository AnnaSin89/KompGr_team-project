
from math import isfinite
from pathlib import Path

from core.mesh import Face, Mesh
from math3d.vectors import Vector2, Vector3


def _parse_coordinates(
    parts: list[str], count: int
) -> list[float]:
    if len(parts) < count:
        raise ValueError("Недостаточно координат")

    coordinates = []

    for part in parts:
        value = float(part)

        if not isfinite(value):
            raise ValueError("Недопустимое значение координаты")

        coordinates.append(value)

    return coordinates[:count]


def _parse_index(value: str, count: int) -> int:
    index = int(value)

    if index > 0:
        index = index - 1
    elif index < 0:
        index = count + index
    else:
        raise ValueError("Индекс OBJ не может быть равен нулю")

    if index < 0 or index >= count:
        raise ValueError("Индекс OBJ выходит за границы списка")

    return index


def _parse_face(parts: list[str], mesh: Mesh) -> Face:
    if len(parts) < 3:
        raise ValueError("Полигон должен содержать минимум 3 вершины")

    vertex_indices = []
    texture_indices = []
    normal_indices = []

    for part in parts:
        indices = part.split("/")

        if len(indices) > 3 or not indices[0] or not indices[-1]:
            raise ValueError("Некорректный формат полигона")

        vertex_indices.append(
            _parse_index(indices[0], len(mesh.vertices))
        )

        if len(indices) > 1 and indices[1]:
            texture_indices.append(
                _parse_index(indices[1], len(mesh.texture_vertices))
            )
        else:
            texture_indices.append(None)

        if len(indices) > 2 and indices[2]:
            normal_indices.append(
                _parse_index(indices[2], len(mesh.normals))
            )
        else:
            normal_indices.append(None)

    return Face(vertex_indices, texture_indices, normal_indices)


def read_obj(path: str | Path) -> Mesh:
    mesh = Mesh()

    with open(path, "r", encoding="utf-8-sig") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.split("#", 1)[0].strip()

            if not line:
                continue

            parts = line.split()

            try:
                if parts[0] == "v":
                    x, y, z = _parse_coordinates(parts[1:], 3)
                    mesh.vertices.append(Vector3(x, y, z))

                elif parts[0] == "vt":
                    u, v = _parse_coordinates(parts[1:], 2)
                    mesh.texture_vertices.append(Vector2(u, v))

                elif parts[0] == "vn":
                    x, y, z = _parse_coordinates(parts[1:], 3)
                    mesh.normals.append(Vector3(x, y, z))

                elif parts[0] == "f":
                    mesh.faces.append(_parse_face(parts[1:], mesh))

            except ValueError as error:
                raise ValueError(
                    f"Ошибка OBJ в строке {line_number}: {error}"
                ) from error

    if not mesh.vertices:
        raise ValueError("OBJ-файл не содержит вершин")

    if not mesh.faces:
        raise ValueError("OBJ-файл не содержит полигонов")

    return mesh
