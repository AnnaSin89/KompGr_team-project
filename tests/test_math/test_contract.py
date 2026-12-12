import unittest
from math import pi
from core.camera import Camera
from core.transform import Transform
from math3d.vectors import Vector2, Vector3, Vector4
from math3d.matrices import Matrix3, Matrix4


class MathContractTest(unittest.TestCase):
    def test_vector_fields(self):
        self.assertEqual(Vector2(1.0, 2.0).y, 2.0)
        self.assertEqual(Vector3(1.0, 2.0, 3.0).z, 3.0)
        self.assertEqual(Vector4(1.0, 2.0, 3.0, 1.0).w, 1.0)

    def test_matrix_storage(self):
        for cls, n in [(Matrix3, 3), (Matrix4, 4)]:
            matrix = cls([[0.0] * n for _ in range(n)])
            self.assertEqual(len(matrix.data), n)
            self.assertTrue(all(len(row) == n for row in matrix.data))

    def test_transform_defaults(self):
        a, b = Transform(), Transform()
        self.assertEqual(a.scale, Vector3(1.0, 1.0, 1.0))
        self.assertIsNot(a.translation, b.translation)
        self.assertIsNot(a.rotation, b.rotation)
        self.assertIsNot(a.scale, b.scale)

    def test_camera_defaults(self):
        a, b = Camera(0), Camera(1)
        self.assertAlmostEqual(a.fov, pi / 4)
        self.assertEqual(a.position, Vector3(0.0, 0.0, -5.0))
        self.assertIsNot(a.position, b.position)
        self.assertLess(a.near, a.far)
