from math import tan, pi

from core.camera import Camera
from math3d.vectors import Vector3, Vector4
from math3d.matrices import Matrix4


def view_matrix(camera: Camera) -> Matrix4:
    z = (camera.target - camera.position).normalized()
    x = camera.up.cross(z).normalized()
    y = z.cross(x).normalized()

    return Matrix4([
        [x.x, x.y, x.z, -x.dot(camera.position)],
        [y.x, y.y, y.z, -y.dot(camera.position)],
        [z.x, z.y, z.z, -z.dot(camera.position)],
        [0, 0, 0, 1]
    ])


def projection_matrix(camera: Camera, aspect: float) -> Matrix4:
    if not aspect > 0:
        raise ValueError("Некорректное соотношение сторон")

    if not 0 < camera.near < camera.far:
        raise ValueError("Некорректные границы видимости")

    if not 0 < camera.fov < pi / 2:
        raise ValueError("Некорректный угол обзора")

    n = camera.near
    f = camera.far
    t = 1 / tan(camera.fov)

    return Matrix4([
        [t, 0, 0, 0],
        [0, t / aspect, 0, 0],
        [0, 0, (f + n) / (f - n), -2 * f * n / (f - n)],
        [0, 0, 1, 0]
    ])


def to_clip(vertex: Vector3, mvp: Matrix4) -> Vector4:
    return mvp @ Vector4(vertex.x, vertex.y, vertex.z, 1)


def perspective_divide(vertex: Vector4) -> Vector3:
    if vertex.w == 0:
        raise ValueError("Перспективное деление на ноль")

    return Vector3(
        vertex.x / vertex.w,
        vertex.y / vertex.w,
        vertex.z / vertex.w
    )


def viewport(vertex: Vector3, width: int, height: int) -> Vector3:
    if width <= 0 or height <= 0:
        raise ValueError("Некорректный размер экрана")

    x = (vertex.x + 1) * (width - 1) / 2
    y = (1 - vertex.y) * (height - 1) / 2

    return Vector3(x, y, vertex.z)