from core.mesh import Mesh


def remove_vertices(mesh: Mesh, indices: list[int]) -> Mesh:
    raise NotImplementedError("Часть 1: remove_vertices")


def remove_faces(mesh: Mesh, indices: list[int], remove_unused: bool = False) -> Mesh:
    raise NotImplementedError("Часть 1: remove_faces")
