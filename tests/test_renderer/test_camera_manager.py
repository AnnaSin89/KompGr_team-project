
import unittest

from core.camera import Camera
from core.scene import Scene
from renderer.camera_manager import (
    add_camera,
    remove_camera,
    select_camera,
)


class TestCameraManager(unittest.TestCase):
    def setUp(self):
        self.scene = Scene()

    def test_default_camera(self):
        self.assertEqual(len(self.scene.cameras), 1)
        self.assertEqual(self.scene.active_camera_id, 0)

    def test_add_camera(self):
        camera = Camera(id=1, name="Camera 2")
        add_camera(self.scene, camera)

        self.assertEqual(len(self.scene.cameras), 2)
        self.assertIn(camera, self.scene.cameras)
        self.assertEqual(self.scene.active_camera_id, 0)

    def test_duplicate_camera_id(self):
        with self.assertRaises(ValueError):
            add_camera(self.scene, Camera(id=0))

        self.assertEqual(len(self.scene.cameras), 1)

    def test_select_camera(self):
        add_camera(self.scene, Camera(id=1))
        select_camera(self.scene, 1)

        self.assertEqual(self.scene.active_camera_id, 1)

    def test_select_missing_camera(self):
        with self.assertRaises(ValueError):
            select_camera(self.scene, 99)

        self.assertEqual(self.scene.active_camera_id, 0)

    def test_remove_inactive_camera(self):
        add_camera(self.scene, Camera(id=1))
        remove_camera(self.scene, 1)

        self.assertEqual(len(self.scene.cameras), 1)
        self.assertEqual(self.scene.active_camera_id, 0)

    def test_remove_active_camera(self):
        add_camera(self.scene, Camera(id=1))
        select_camera(self.scene, 1)
        remove_camera(self.scene, 1)

        self.assertEqual(len(self.scene.cameras), 1)
        self.assertEqual(self.scene.active_camera_id, 0)

    def test_remove_default_camera(self):
        add_camera(self.scene, Camera(id=5))
        remove_camera(self.scene, 0)

        self.assertEqual(len(self.scene.cameras), 1)
        self.assertEqual(self.scene.active_camera_id, 5)

    def test_remove_last_camera(self):
        with self.assertRaises(ValueError):
            remove_camera(self.scene, 0)

        self.assertEqual(len(self.scene.cameras), 1)

    def test_remove_missing_camera(self):
        with self.assertRaises(ValueError):
            remove_camera(self.scene, 99)

        self.assertEqual(len(self.scene.cameras), 1)


if __name__ == "__main__":
    unittest.main()
