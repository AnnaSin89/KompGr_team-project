from math import sin, cos
from copy import deepcopy

from core.transform import Transform
from core.mesh import Mesh
from math3d.vectors import Vector3, Vector4
from math3d.matrices import Matrix3, Matrix4


def scale_matrix(scale: Vector3) -> Matrix4:
    if scale.x == 0 or scale.y == 0 or scale.z == 0:
        raise ValueError("Масштаб не может быть нулевым")

    return Matrix4([
        [scale.x, 0, 0, 0],
        [0, scale.y, 0, 0],
        [0, 0, scale.z, 0],
        [0, 0, 0, 1]
    ])


def rotation_matrix(rotation: Vector3) -> Matrix4:
    cx = cos(rotation.x)
    sx = sin(rotation.x)

    cy = cos(rotation.y)
    sy = sin(rotation.y)

    cz = cos(rotation.z)
    sz = sin(rotation.z)

    rx = Matrix4([
        [1, 0, 0, 0],
        [0, cx, sx, 0],
        [0, -sx, cx, 0],
        [0, 0, 0, 1]
    ])

    ry = Matrix4([
        [cy, 0, sy, 0],
        [0, 1, 0, 0],
        [-sy, 0, cy, 0],
        [0, 0, 0, 1]
    ])

    rz = Matrix4([
        [cz, sz, 0, 0],
        [-sz, cz, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])

    return rz @ ry @ rx


def translation_matrix(translation: Vector3) -> Matrix4:
    return Matrix4([
        [1, 0, 0, translation.x],
        [0, 1, 0, translation.y],
        [0, 0, 1, translation.z],
        [0, 0, 0, 1]
    ])


def model_matrix(transform: Transform) -> Matrix4:
    s = scale_matrix(transform.scale)
    r = rotation_matrix(transform.rotation)
    t = translation_matrix(transform.translation)

    return t @ r @ s


def normal_matrix(transform: Transform) -> Matrix3:
    matrix = model_matrix(transform)

    data = []

    for i in range(3):
        row = []
        for j in range(3):
            row.append(matrix.data[i][j])
        data.append(row)

    return Matrix3(data).inverse().transpose()


def transform_point(point: Vector3, matrix: Matrix4) -> Vector3:
    vertex = Vector4(point.x, point.y, point.z, 1)
    result = matrix @ vertex

    return Vector3(result.x, result.y, result.z)


def transform_mesh(mesh: Mesh, transform: Transform) -> Mesh:
    matrix = model_matrix(transform)
    normals_matrix = normal_matrix(transform)

    result = deepcopy(mesh)

    for i in range(len(mesh.vertices)):
        result.vertices[i] = transform_point(
            mesh.vertices[i], matrix
        )

    for i in range(len(mesh.normals)):
        normal = normals_matrix @ mesh.normals[i]
        result.normals[i] = normal.normalized()

    return result