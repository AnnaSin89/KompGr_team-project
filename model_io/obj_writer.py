
from math import isfinite
from pathlib import Path

from core.mesh import Mesh


def _format_coordinates(*coordinates: float) -> str:
    if not all(isfinite(value) for value in coordinates):
        raise ValueError("Недопустимое значение координаты")

    return " ".join(str(value) for value in coordinates)


def _format_index(index: int, count: int) -> str:
    if not isinstance(index, int) or index < 0 or index >= count:
        raise ValueError("Индекс выходит за границы списка")

    return str(index + 1)


def _format_face_vertex(
    vertex: str,
    texture: str | None,
    normal: str | None
) -> str:
    if texture is not None and normal is not None:
        return f"{vertex}/{texture}/{normal}"

    if texture is not None:
        return f"{vertex}/{texture}"

    if normal is not None:
        return f"{vertex}//{normal}"

    return vertex


def write_obj(mesh: Mesh, path: str | Path) -> None:
    if not mesh.vertices:
        raise ValueError("Модель не содержит вершин")

    if not mesh.faces:
        raise ValueError("Модель не содержит полигонов")

    lines = ["# OBJ model"]

    # Вершины
    for vertex in mesh.vertices:
        coordinates = _format_coordinates(
            vertex.x, vertex.y, vertex.z
        )
        lines.append(f"v {coordinates}")

    # Текстурные координаты
    for texture in mesh.texture_vertices:
        coordinates = _format_coordinates(texture.x, texture.y)
        lines.append(f"vt {coordinates}")

    # Нормали
    for normal in mesh.normals:
        coordinates = _format_coordinates(
            normal.x, normal.y, normal.z
        )
        lines.append(f"vn {coordinates}")

    # Полигоны
    for face in mesh.faces:
        count = len(face.vertex_indices)

        if count < 3:
            raise ValueError(
                "Полигон должен содержать минимум 3 вершины"
            )

        if (
            len(face.texture_indices) != count
            or len(face.normal_indices) != count
        ):
            raise ValueError(
                "Списки индексов полигона имеют разную длину"
            )

        parts = []

        for i in range(count):
            vertex = _format_index(
                face.vertex_indices[i], len(mesh.vertices)
            )

            texture = None
            normal = None

            if face.texture_indices[i] is not None:
                texture = _format_index(
                    face.texture_indices[i],
                    len(mesh.texture_vertices)
                )

            if face.normal_indices[i] is not None:
                normal = _format_index(
                    face.normal_indices[i],
                    len(mesh.normals)
                )

            parts.append(
                _format_face_vertex(vertex, texture, normal)
            )

        lines.append("f " + " ".join(parts))

    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write("\n".join(lines) + "\n")
