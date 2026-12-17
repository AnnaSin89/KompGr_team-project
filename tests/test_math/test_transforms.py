import unittest
from math import pi

from core.transform import Transform
from math3d.vectors import Vector3
from math3d.matrices import Matrix4
from math3d.transforms import (
    scale_matrix,
    rotation_matrix,
    translation_matrix,
    model_matrix,
    transform_point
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


if __name__ == "__main__":
    unittest.main()