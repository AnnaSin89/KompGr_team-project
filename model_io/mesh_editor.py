
from copy import deepcopy

from core.mesh import Mesh


def _validate_indices(
    indices: list[int], count: int
) -> set[int]:
    for index in indices:
        if type(index) is not int or index < 0 or index >= count:
            raise ValueError(f"Недопустимый индекс: {index}")

    return set(indices)


def _remove_vertices(
    mesh: Mesh, indices: set[int]
) -> None:
    # Удаляем связанные полигоны
    mesh.faces = [
        face for face in mesh.faces
        if not any(
            index in indices
            for index in face.vertex_indices
        )
    ]

    new_vertices = []
    index_map = {}

    # Создаём соответствие старых и новых индексов
    for old_index, vertex in enumerate(mesh.vertices):
        if old_index not in indices:
            index_map[old_index] = len(new_vertices)
            new_vertices.append(vertex)

    mesh.vertices = new_vertices

    # Обновляем индексы оставшихся полигонов
    for face in mesh.faces:
        face.vertex_indices = [
            index_map[index]
            for index in face.vertex_indices
        ]


def remove_vertices(
    mesh: Mesh, indices: list[int]
) -> Mesh:
    indices_to_remove = _validate_indices(
        indices, len(mesh.vertices)
    )

    result = deepcopy(mesh)

    _remove_vertices(result, indices_to_remove)

    return result


def remove_faces(
    mesh: Mesh,
    indices: list[int],
    remove_unused: bool = False
) -> Mesh:
    indices_to_remove = _validate_indices(
        indices, len(mesh.faces)
    )

    result = deepcopy(mesh)

    result.faces = [
        face for index, face in enumerate(result.faces)
        if index not in indices_to_remove
    ]

    if remove_unused:
        used_vertices = set()

        for face in result.faces:
            used_vertices.update(face.vertex_indices)

        unused_vertices = set(
            range(len(result.vertices))
        ) - used_vertices

        _remove_vertices(result, unused_vertices)

    return result
