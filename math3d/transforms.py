from core.transform import Transform
from core.mesh import Mesh
from math3d.vectors import Vector3
from math3d.matrices import Matrix3, Matrix4


def scale_matrix(scale: Vector3) -> Matrix4:
    raise NotImplementedError("Часть 2: scale_matrix")


def rotation_matrix(rotation: Vector3) -> Matrix4:
    raise NotImplementedError("Часть 2: rotation_matrix")


def translation_matrix(translation: Vector3) -> Matrix4:
    raise NotImplementedError("Часть 2: translation_matrix")


def model_matrix(transform: Transform) -> Matrix4:
    raise NotImplementedError("Часть 2: model_matrix")


def normal_matrix(transform: Transform) -> Matrix3:
    raise NotImplementedError("Часть 2: normal_matrix")


def transform_point(point: Vector3, matrix: Matrix4) -> Vector3:
    raise NotImplementedError("Часть 2: transform_point")


def transform_mesh(mesh: Mesh, transform: Transform) -> Mesh:
    raise NotImplementedError("Часть 2: transform_mesh")
