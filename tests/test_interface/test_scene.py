
import unittest

from core.camera import Camera
from core.mesh import Mesh
from core.model import Model
from core.scene import Scene


class SceneTest(unittest.TestCase):

    def _create_model(self, model_id: int) -> Model:
        return Model(
            id=model_id,
            name=f"Model {model_id}",
            mesh=Mesh()
        )

    def test_empty_scene(self):
        scene = Scene()

        self.assertEqual(scene.models, [])
        self.assertIsNone(scene.active_model_id)
        self.assertIsNone(scene.get_active_model())

    def test_add_first_model(self):
        scene = Scene()
        model = self._create_model(10)

        scene.add_model(model)

        self.assertEqual(len(scene.models), 1)
        self.assertEqual(scene.active_model_id, 10)
        self.assertIs(scene.get_active_model(), model)

    def test_add_multiple_models(self):
        scene = Scene()
        first = self._create_model(10)
        second = self._create_model(20)

        scene.add_model(first)
        scene.add_model(second)

        self.assertEqual(scene.models, [first, second])
        self.assertEqual(scene.active_model_id, 10)
        self.assertIs(scene.get_active_model(), first)

    def test_duplicate_model_id(self):
        scene = Scene()
        model = self._create_model(10)

        scene.add_model(model)

        with self.assertRaises(ValueError):
            scene.add_model(self._create_model(10))

        self.assertEqual(len(scene.models), 1)
        self.assertIs(scene.get_active_model(), model)

    def test_select_model(self):
        scene = Scene()
        first = self._create_model(10)
        second = self._create_model(50)

        scene.add_model(first)
        scene.add_model(second)
        scene.select_model(50)

        self.assertEqual(scene.active_model_id, 50)
        self.assertIs(scene.get_active_model(), second)

    def test_select_missing_model(self):
        scene = Scene()
        model = self._create_model(10)
        scene.add_model(model)

        with self.assertRaises(ValueError):
            scene.select_model(99)

        self.assertIs(scene.get_active_model(), model)

    def test_remove_inactive_model(self):
        scene = Scene()
        first = self._create_model(10)
        second = self._create_model(20)

        scene.add_model(first)
        scene.add_model(second)
        scene.remove_model(20)

        self.assertEqual(scene.models, [first])
        self.assertEqual(scene.active_model_id, 10)
        self.assertIs(scene.get_active_model(), first)

    def test_remove_active_model(self):
        scene = Scene()
        first = self._create_model(10)
        second = self._create_model(20)
        third = self._create_model(30)

        scene.add_model(first)
        scene.add_model(second)
        scene.add_model(third)

        scene.select_model(20)
        scene.remove_model(20)

        self.assertEqual(scene.models, [first, third])
        self.assertEqual(scene.active_model_id, 10)
        self.assertIs(scene.get_active_model(), first)

    def test_remove_last_model(self):
        scene = Scene()
        scene.add_model(self._create_model(10))

        scene.remove_model(10)

        self.assertEqual(scene.models, [])
        self.assertIsNone(scene.active_model_id)
        self.assertIsNone(scene.get_active_model())

    def test_remove_missing_model(self):
        scene = Scene()
        model = self._create_model(10)
        scene.add_model(model)

        with self.assertRaises(ValueError):
            scene.remove_model(99)

        self.assertEqual(scene.models, [model])
        self.assertIs(scene.get_active_model(), model)

    def test_add_model_after_removal(self):
        scene = Scene()
        scene.add_model(self._create_model(10))
        scene.remove_model(10)

        model = self._create_model(20)
        scene.add_model(model)

        self.assertEqual(scene.active_model_id, 20)
        self.assertIs(scene.get_active_model(), model)

    def test_invalid_active_model(self):
        scene = Scene()
        scene.active_model_id = 99

        with self.assertRaises(ValueError):
            scene.get_active_model()

    def test_default_active_camera(self):
        scene = Scene()

        self.assertEqual(len(scene.cameras), 1)
        self.assertEqual(scene.active_camera_id, 0)
        self.assertIs(
            scene.get_active_camera(),
            scene.cameras[0]
        )

    def test_get_selected_camera(self):
        scene = Scene()
        camera = Camera(id=50)

        scene.cameras.append(camera)
        scene.active_camera_id = 50

        self.assertIs(scene.get_active_camera(), camera)

    def test_invalid_active_camera(self):
        scene = Scene()
        scene.active_camera_id = 99

        with self.assertRaises(ValueError):
            scene.get_active_camera()

    def test_independent_scenes(self):
        first = Scene()
        second = Scene()

        first.add_model(self._create_model(10))
        first.cameras[0].position.x = 100

        self.assertEqual(second.models, [])
        self.assertIsNone(second.active_model_id)
        self.assertEqual(second.cameras[0].position.x, 0)

        self.assertIsNot(first.models, second.models)
        self.assertIsNot(first.cameras, second.cameras)

    def test_independent_models(self):
        first = self._create_model(10)
        second = self._create_model(20)

        first.transform.translation.x = 100

        self.assertEqual(second.transform.translation.x, 0)
        self.assertIsNot(first.transform, second.transform)
        self.assertIsNot(first.mesh, second.mesh)
