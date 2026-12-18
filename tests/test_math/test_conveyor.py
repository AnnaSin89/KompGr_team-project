import unittest
from math import pi

from core.camera import Camera
from math3d.vectors import Vector3, Vector4
from math3d.matrices import Matrix4
from math3d.conveyor import (
    view_matrix,
    projection_matrix,
    to_clip,
    perspective_divide,
    viewport
)


class TestConveyor(unittest.TestCase):

    def test_view_matrix(self):
        camera = Camera(id=1)

        self.assertEqual(view_matrix(camera).data, [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 5],
            [0, 0, 0, 1]
        ])

    def test_camera_position(self):
        camera = Camera(
            id=1,
            position=Vector3(1, 2, 3),
            target=Vector3(2, 2, 3)
        )

        matrix = view_matrix(camera)
        result = to_clip(camera.position, matrix)

        self.assertEqual(result, Vector4(0, 0, 0, 1))

        result = to_clip(camera.target, matrix)
        self.assertEqual(result, Vector4(0, 0, 1, 1))

    def test_invalid_camera_direction(self):
        camera = Camera(id=1)
        camera.target = camera.position

        with self.assertRaises(ValueError):
            view_matrix(camera)

    def test_invalid_camera_up(self):
        camera = Camera(id=1)
        camera.up = Vector3(0, 0, 1)

        with self.assertRaises(ValueError):
            view_matrix(camera)

    def test_projection_near_far(self):
        camera = Camera(id=1, near=1, far=10)
        matrix = projection_matrix(camera, 1)

        near = to_clip(Vector3(0, 0, 1), matrix)
        far = to_clip(Vector3(0, 0, 10), matrix)

        self.assertAlmostEqual(
            perspective_divide(near).z, -1
        )
        self.assertAlmostEqual(
            perspective_divide(far).z, 1
        )

    def test_projection_aspect(self):
        camera = Camera(id=1, fov=pi / 4)
        matrix = projection_matrix(camera, 0.5)

        self.assertAlmostEqual(matrix.data[0][0], 1)
        self.assertAlmostEqual(matrix.data[1][1], 2)

    def test_invalid_aspect(self):
        with self.assertRaises(ValueError):
            projection_matrix(Camera(id=1), 0)

    def test_invalid_near_far(self):
        camera = Camera(id=1, near=10, far=1)

        with self.assertRaises(ValueError):
            projection_matrix(camera, 1)

    def test_invalid_fov(self):
        camera = Camera(id=1, fov=0)

        with self.assertRaises(ValueError):
            projection_matrix(camera, 1)

    def test_to_clip(self):
        result = to_clip(
            Vector3(1, 2, 3),
            Matrix4.identity()
        )

        self.assertEqual(result, Vector4(1, 2, 3, 1))

    def test_perspective_divide(self):
        result = perspective_divide(Vector4(2, 4, 6, 2))

        self.assertEqual(result, Vector3(1, 2, 3))

    def test_perspective_divide_zero(self):
        with self.assertRaises(ValueError):
            perspective_divide(Vector4(1, 2, 3, 0))

    def test_viewport_center(self):
        result = viewport(Vector3(0, 0, 0), 800, 600)

        self.assertEqual(result, Vector3(399.5, 299.5, 0))

    def test_viewport_corners(self):
        self.assertEqual(
            viewport(Vector3(-1, 1, -1), 800, 600),
            Vector3(0, 0, -1)
        )

        self.assertEqual(
            viewport(Vector3(1, -1, 1), 800, 600),
            Vector3(799, 599, 1)
        )

    def test_invalid_viewport(self):
        with self.assertRaises(ValueError):
            viewport(Vector3(0, 0, 0), 0, 600)

    def test_full_conveyor(self):
        camera = Camera(id=1)

        m = Matrix4.identity()
        v = view_matrix(camera)
        p = projection_matrix(camera, 600 / 800)

        mvp = p @ v @ m

        clip = to_clip(Vector3(0, 0, 0), mvp)
        ndc = perspective_divide(clip)
        screen = viewport(ndc, 800, 600)

        self.assertAlmostEqual(clip.w, 5)
        self.assertAlmostEqual(screen.x, 399.5)
        self.assertAlmostEqual(screen.y, 299.5)


if __name__ == "__main__":
    unittest.main()