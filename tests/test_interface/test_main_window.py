import unittest
from unittest.mock import Mock, patch

from core.camera import Camera
from core.mesh import Mesh
from core.model import Model
from core.scene import Scene
from gui.main_window import MainWindow
from main import main


class MainWindowTest(unittest.TestCase):

    def setUp(self):
        self.window = MainWindow.__new__(MainWindow)

        self.window.scene = Scene()
        self.window.model_list = Mock()
        self.window.camera_list = Mock()
        self.window.status_var = Mock()

    @patch("main.MainWindow")
    @patch("main.tk.Tk")
    def test_application_start(self, mock_tk, mock_window):
        main()

        mock_tk.assert_called_once_with()

        mock_window.assert_called_once_with(
            mock_tk.return_value
        )

        mock_tk.return_value.mainloop.assert_called_once_with()

    def test_refresh_empty_model_list(self):
        self.window.refresh_model_list()

        self.window.model_list.delete.assert_called_once_with(
            0, "end"
        )

        self.window.model_list.insert.assert_not_called()

    def test_refresh_model_list(self):
        self.window.scene.add_model(
            Model(id=10, name="Cube", mesh=Mesh())
        )

        self.window.scene.add_model(
            Model(id=20, name="Sphere", mesh=Mesh())
        )

        self.window.refresh_model_list()

        self.assertEqual(
            self.window.model_list.insert.call_count,
            2
        )

        self.window.model_list.insert.assert_any_call(
            "end", "Cube"
        )

        self.window.model_list.insert.assert_any_call(
            "end", "Sphere"
        )

    def test_active_model_selection(self):
        self.window.scene.add_model(
            Model(id=10, name="Cube", mesh=Mesh())
        )

        self.window.scene.add_model(
            Model(id=20, name="Sphere", mesh=Mesh())
        )

        self.window.scene.select_model(20)

        self.window.refresh_model_list()

        self.window.model_list.selection_set.assert_called_once_with(
            1
        )

    def test_default_camera_list(self):
        self.window.refresh_camera_list()

        self.window.camera_list.insert.assert_called_once_with(
            "end", "Camera 1"
        )

        self.window.camera_list.selection_set.assert_called_once_with(
            0
        )

    def test_active_camera_selection(self):
        self.window.scene.cameras.append(
            Camera(id=50, name="Camera 2")
        )

        self.window.scene.active_camera_id = 50

        self.window.refresh_camera_list()

        self.assertEqual(
            self.window.camera_list.insert.call_count,
            2
        )

        self.window.camera_list.selection_set.assert_called_once_with(
            1
        )

    def test_status_message(self):
        self.window.set_status("Модель загружена")

        self.window.status_var.set.assert_called_once_with(
            "Модель загружена"
        )


if __name__ == "__main__":
    unittest.main()
