
from dataclasses import dataclass

from math3d.vectors import Vector2, Vector3, Vector4


@dataclass
class ClipVertex:
    position: Vector4
    uv: Vector2 | None
    normal: Vector3


def interpolate_vertex(
    a: ClipVertex, b: ClipVertex, t: float
) -> ClipVertex:
    p = a.position
    q = b.position

    position = Vector4(
        p.x + (q.x - p.x) * t,
        p.y + (q.y - p.y) * t,
        p.z + (q.z - p.z) * t,
        p.w + (q.w - p.w) * t,
    )

    uv = None

    if a.uv is not None and b.uv is not None:
        uv = Vector2(
            a.uv.x + (b.uv.x - a.uv.x) * t,
            a.uv.y + (b.uv.y - a.uv.y) * t,
        )

    normal = Vector3(
        a.normal.x + (b.normal.x - a.normal.x) * t,
        a.normal.y + (b.normal.y - a.normal.y) * t,
        a.normal.z + (b.normal.z - a.normal.z) * t,
    )

    return ClipVertex(position, uv, normal)


def plane_distance(vertex: ClipVertex, plane: int) -> float:
    p = vertex.position

    distances = (
        p.w + p.x,
        p.w - p.x,
        p.w + p.y,
        p.w - p.y,
        p.w + p.z,
        p.w - p.z,
        p.w - 1e-8,
    )

    return distances[plane]


def clip_polygon(
    vertices: list[ClipVertex], plane: int
) -> list[ClipVertex]:
    if not vertices:
        return []

    result = []

    previous = vertices[-1]
    previous_distance = plane_distance(previous, plane)

    for current in vertices:
        current_distance = plane_distance(current, plane)

        previous_inside = previous_distance >= 0
        current_inside = current_distance >= 0

        if previous_inside != current_inside:
            t = previous_distance / (
                previous_distance - current_distance
            )

            result.append(
                interpolate_vertex(previous, current, t)
            )

        if current_inside:
            result.append(current)

        previous = current
        previous_distance = current_distance

    return result


def clip_triangle(
    v0: ClipVertex,
    v1: ClipVertex,
    v2: ClipVertex,
) -> list[tuple[ClipVertex, ClipVertex, ClipVertex]]:
    vertices = [v0, v1, v2]

    for plane in range(7):
        vertices = clip_polygon(vertices, plane)

        if len(vertices) < 3:
            return []

    triangles = []

    for i in range(1, len(vertices) - 1):
        triangles.append(
            (vertices[0], vertices[i], vertices[i + 1])
        )

    return triangles
