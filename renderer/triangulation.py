
from copy import deepcopy

from core.mesh import Face, Mesh


def triangulate(mesh: Mesh) -> Mesh:
    result = deepcopy(mesh)
    result.faces = []

    for face in mesh.faces:
        for i in range(1, len(face.vertex_indices) - 1):
            corners = [0, i, i + 1]

            triangle = Face(
                vertex_indices=[face.vertex_indices[j] for j in corners],
                texture_indices=[face.texture_indices[j] for j in corners],
                normal_indices=[face.normal_indices[j] for j in corners],
            )

            result.faces.append(triangle)

    return result
