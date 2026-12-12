from dataclasses import dataclass, field

from math3d.vectors import Vector2, Vector3


@dataclass
class Face:
    vertex_indices: list[int]
    texture_indices: list[int | None]
    normal_indices: list[int | None]


@dataclass
class Mesh:
    vertices: list[Vector3] = field(default_factory=list)
    texture_vertices: list[Vector2] = field(default_factory=list)
    normals: list[Vector3] = field(default_factory=list)
    faces: list[Face] = field(default_factory=list)
