from core.camera import Camera
from math3d.vectors import Vector3, Vector4
from math3d.matrices import Matrix4


def view_matrix(camera: Camera) -> Matrix4:
    raise NotImplementedError("Часть 2: view_matrix")


def projection_matrix(camera: Camera, aspect: float) -> Matrix4:
    raise NotImplementedError("Часть 2: projection_matrix")


def to_clip(vertex: Vector3, mvp: Matrix4) -> Vector4:
    raise NotImplementedError("Часть 2: to_clip")


def perspective_divide(vertex: Vector4) -> Vector3:
    raise NotImplementedError("Часть 2: perspective_divide")


def viewport(vertex: Vector3, width: int, height: int) -> Vector3:
    raise NotImplementedError("Часть 2: viewport")
