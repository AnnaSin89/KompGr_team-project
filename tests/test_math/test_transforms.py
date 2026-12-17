import unittest
from math import pi

from core.mesh import Mesh, Face
from core.transform import Transform
from math3d.vectors import Vector2, Vector3
from math3d.matrices import Matrix3, Matrix4
from math3d.transforms import (
    scale_matrix,
    rotation_matrix,
    translation_matrix,
    model_matrix,
    transform_point,
    normal_matrix,
    transform_mesh
)


class TestTransforms(unittest.TestCase):

    def test_scale(self):
        matrix = scale_matrix(Vector3(2, 3, 4))
        point = Vector3(1, 2, 3)

        self.assertEqual(
            transform_point(point, matrix),
            Vector3(2, 6, 12)
        )

        matrix = scale_matrix(Vector3(-1, 1, 1))
        self.assertEqual(
            transform_point(point, matrix),
            Vector3(-1, 2, 3)
        )

    def test_scale_zero(self):
        with self.assertRaises(ValueError):
            scale_matrix(Vector3(1, 0, 1))

    def test_translation(self):
        matrix = translation_matrix(Vector3(5, 6, 7))
        point = Vector3(1, 2, 3)

        self.assertEqual(
            transform_point(point, matrix),
            Vector3(6, 8, 10)
        )

    def test_rotation_x(self):
        matrix = rotation_matrix(Vector3(pi / 2, 0, 0))
        result = transform_point(Vector3(0, 1, 0), matrix)

        self.assertAlmostEqual(result.x, 0)
        self.assertAlmostEqual(result.y, 0)
        self.assertAlmostEqual(result.z, -1)

    def test_rotation_y(self):
        matrix = rotation_matrix(Vector3(0, pi / 2, 0))
        result = transform_point(Vector3(0, 0, 1), matrix)

        self.assertAlmostEqual(result.x, 1)
        self.assertAlmostEqual(result.y, 0)
        self.assertAlmostEqual(result.z, 0)

    def test_rotation_z(self):
        matrix = rotation_matrix(Vector3(0, 0, pi / 2))
        result = transform_point(Vector3(1, 0, 0), matrix)

        self.assertAlmostEqual(result.x, 0)
        self.assertAlmostEqual(result.y, -1)
        self.assertAlmostEqual(result.z, 0)

    def test_rotation_order(self):
        matrix = rotation_matrix(
            Vector3(pi / 2, pi / 2, pi / 2)
        )
        result = transform_point(Vector3(1, 2, 3), matrix)

        self.assertAlmostEqual(result.x, 3)
        self.assertAlmostEqual(result.y, 2)
        self.assertAlmostEqual(result.z, -1)

    def test_default_model_matrix(self):
        self.assertEqual(
            model_matrix(Transform()),
            Matrix4.identity()
        )

    def test_model_matrix(self):
        transform = Transform(
            translation=Vector3(10, 20, 30),
            rotation=Vector3(0, 0, pi / 2),
            scale=Vector3(2, 3, 4)
        )

        matrix = model_matrix(transform)
        result = transform_point(Vector3(1, 2, 3), matrix)

        self.assertAlmostEqual(result.x, 16)
        self.assertAlmostEqual(result.y, 18)
        self.assertAlmostEqual(result.z, 42)

    def test_point_not_changed(self):
        point = Vector3(1, 2, 3)
        matrix = translation_matrix(Vector3(5, 6, 7))

        transform_point(point, matrix)

        self.assertEqual(point, Vector3(1, 2, 3))

    def test_normal_matrix_default(self):
        self.assertEqual(
            normal_matrix(Transform()),
            Matrix3.identity()
        )

    def test_normal_matrix_scale(self):
        transform = Transform(scale=Vector3(2, 4, 5))

        self.assertEqual(normal_matrix(transform).data, [
            [0.5, 0, 0],
            [0, 0.25, 0],
            [0, 0, 0.2]
        ])

    def test_normal_matrix_translation(self):
        transform = Transform(
            translation=Vector3(5, 6, 7)
        )

        self.assertEqual(
            normal_matrix(transform),
            Matrix3.identity()
        )

    def test_normal_perpendicular(self):
        transform = Transform(scale=Vector3(2, 1, 1))

        normal = Vector3(1, 1, 0)
        tangent = Vector3(1, -1, 0)

        new_normal = normal_matrix(transform) @ normal
        new_tangent = transform_point(
            tangent, model_matrix(transform)
        )

        self.assertAlmostEqual(
            new_normal.dot(new_tangent), 0
        )

    def test_transform_mesh(self):
        mesh = Mesh(
            vertices=[
                Vector3(0, 0, 0),
                Vector3(1, 0, 0),
                Vector3(0, 1, 0)
            ],
            texture_vertices=[
                Vector2(0, 0),
                Vector2(1, 0),
                Vector2(0, 1)
            ],
            normals=[Vector3(0, 0, 1)],
            faces=[Face(
                [0, 1, 2],
                [0, 1, 2],
                [0, 0, 0]
            )]
        )

        transform = Transform(
            translation=Vector3(5, 0, 0),
            scale=Vector3(2, 2, 2)
        )

        result = transform_mesh(mesh, transform)

        self.assertEqual(result.vertices, [
            Vector3(5, 0, 0),
            Vector3(7, 0, 0),
            Vector3(5, 2, 0)
        ])

        self.assertEqual(result.normals, [
            Vector3(0, 0, 1)
        ])

        self.assertEqual(
            result.texture_vertices,
            mesh.texture_vertices
        )
        self.assertEqual(result.faces, mesh.faces)

        self.assertEqual(
            mesh.vertices[0], Vector3(0, 0, 0)
        )

        result.vertices[0].x = 100
        result.texture_vertices[0].x = 100
        result.normals[0].z = 100
        result.faces[0].vertex_indices[0] = 2

        self.assertEqual(mesh.vertices[0].x, 0)
        self.assertEqual(mesh.texture_vertices[0].x, 0)
        self.assertEqual(mesh.normals[0].z, 1)
        self.assertEqual(
            mesh.faces[0].vertex_indices[0], 0
        )

    def test_mesh_without_normals(self):
        mesh = Mesh(vertices=[Vector3(1, 2, 3)])

        result = transform_mesh(mesh, Transform())

        self.assertEqual(result.vertices, mesh.vertices)
        self.assertEqual(result.normals, [])

    def test_normal_matrix_zero_scale(self):
        transform = Transform(scale=Vector3(0, 1, 1))

        with self.assertRaises(ValueError):
            normal_matrix(transform)


if __name__ == "__main__":
    unittest.main()