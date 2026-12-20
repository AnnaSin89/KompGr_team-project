import unittest
from math import pi

from core.camera import Camera
from math3d.vectors import Vector3
from math3d.conveyor import view_matrix
from math3d.camera_controller import (
    orbit,
    pan,
    zoom,
    move
)


class TestCameraController(unittest.TestCase):

    def test_orbit_yaw(self):
        camera = Camera(id=1)

        orbit(camera, pi / 2, 0)

        self.assertAlmostEqual(camera.position.x, 5)
        self.assertAlmostEqual(camera.position.y, 0)
        self.assertAlmostEqual(camera.position.z, 0)

        self.assertEqual(camera.target, Vector3(0, 0, 0))

    def test_orbit_pitch(self):
        camera = Camera(id=1)

        orbit(camera, 0, pi / 4)

        self.assertAlmostEqual(
            camera.position.y, 5 / 2 ** 0.5
        )

        self.assertAlmostEqual(
            camera.position.length(), 5
        )

    def test_orbit_distance(self):
        camera = Camera(
            id=1,
            position=Vector3(1, 2, -2),
            target=Vector3(1, 2, 3)
        )

        orbit(camera, pi / 3, pi / 4)

        distance = (
            camera.position - camera.target
        ).length()

        self.assertAlmostEqual(distance, 5)
        self.assertEqual(camera.target, Vector3(1, 2, 3))

    def test_orbit_limit(self):
        camera = Camera(id=1)

        orbit(camera, 0, pi)

        self.assertLess(camera.position.y, 5)

        view_matrix(camera)

    def test_pan(self):
        camera = Camera(id=1)

        pan(camera, 2, 3)

        self.assertEqual(
            camera.position, Vector3(2, 3, -5)
        )
        self.assertEqual(
            camera.target, Vector3(2, 3, 0)
        )

    def test_pan_rotated_camera(self):
        camera = Camera(
            id=1,
            position=Vector3(-5, 0, 0)
        )

        pan(camera, 2, 0)

        self.assertEqual(
            camera.position, Vector3(-5, 0, -2)
        )
        self.assertEqual(
            camera.target, Vector3(0, 0, -2)
        )

    def test_zoom_in(self):
        camera = Camera(id=1)

        zoom(camera, 2)

        self.assertEqual(
            camera.position, Vector3(0, 0, -3)
        )
        self.assertEqual(
            camera.target, Vector3(0, 0, 0)
        )

    def test_zoom_out(self):
        camera = Camera(id=1)

        zoom(camera, -2)

        self.assertEqual(
            camera.position, Vector3(0, 0, -7)
        )

    def test_zoom_limit(self):
        camera = Camera(id=1)

        zoom(camera, 100)

        self.assertLess(camera.position.z, 0)
        self.assertAlmostEqual(
            camera.position.length(), 0.001
        )

    def test_move(self):
        camera = Camera(id=1)

        move(camera, Vector3(1, 0, 0), 3)

        self.assertEqual(
            camera.position, Vector3(3, 0, -5)
        )
        self.assertEqual(
            camera.target, Vector3(3, 0, 0)
        )

    def test_move_normalized_direction(self):
        camera = Camera(id=1)

        move(camera, Vector3(5, 0, 0), 2)

        self.assertEqual(
            camera.position, Vector3(2, 0, -5)
        )

    def test_move_zero_direction(self):
        camera = Camera(id=1)

        with self.assertRaises(ValueError):
            move(camera, Vector3(0, 0, 0), 2)

    def test_camera_independence(self):
        camera1 = Camera(id=1)
        camera2 = Camera(id=2)

        pan(camera1, 2, 3)
        zoom(camera1, 1)

        self.assertEqual(
            camera2.position, Vector3(0, 0, -5)
        )
        self.assertEqual(
            camera2.target, Vector3(0, 0, 0)
        )


if __name__ == "__main__":
    unittest.main()