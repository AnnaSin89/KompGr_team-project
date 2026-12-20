import unittest
from copy import deepcopy
from math import pi
from core.transform import Transform
from math3d.vectors import Vector3
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from core.scene import Scene
from gui.controller import Controller
from model_io.obj_reader import read_obj


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class ControllerTest(unittest.TestCase):

    def setUp(self):
        self.window = Mock()
        self.window.scene = Scene()

        self.window.buttons = {
            "add_model": Mock(),
            "remove_model": Mock(),
            **{key: Mock() for key in ("apply_transform", "reset_transform", "remove_vertices", "remove_faces")}
        }

        self.window.transform_vars = {
            key: {axis: Mock() for axis in ("x", "y", "z")}
            for key in ("translation", "rotation", "scale")
        }
        self.window.transform_entries = {
            (key, axis): Mock() for key in self.window.transform_vars
            for axis in ("x", "y", "z")
        }
        self.controller = Controller(self.window)

        self.prepare_patcher = patch(
            "gui.controller.prepare_mesh",
            side_effect=deepcopy
        )

        self.mock_prepare = self.prepare_patcher.start()
        self.addCleanup(self.prepare_patcher.stop)

    def test_load_model(self):
        model = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.assertEqual(model.name, "triangle")
        self.assertEqual(model.id, 0)
        self.assertEqual(len(model.mesh.vertices), 3)
        self.assertEqual(len(model.mesh.faces), 1)

        self.assertEqual(
            self.window.scene.models,
            [model]
        )

        self.assertEqual(
            self.window.scene.get_active_model(),
            model
        )

    def test_prepare_mesh_called(self):
        model = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.mock_prepare.assert_called_once_with(
            model.mesh
        )

        self.assertIsNot(
            model.mesh,
            model.render_mesh
        )

    def test_load_without_renderer(self):
        self.mock_prepare.side_effect = NotImplementedError

        model = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.assertIsNone(model.render_mesh)
        self.assertEqual(len(self.window.scene.models), 1)

    def test_load_multiple_models(self):
        first = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        second = self.controller.load_model(
            FIXTURES / "textured_cube.obj"
        )

        self.assertNotEqual(first.id, second.id)
        self.assertEqual(len(self.window.scene.models), 2)

        self.assertEqual(
            self.window.scene.get_active_model(),
            second
        )

    def test_load_same_file_twice(self):
        first = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        second = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.assertNotEqual(first.id, second.id)
        self.assertIsNot(first.mesh, second.mesh)

    def test_invalid_model(self):
        with self.assertRaises(ValueError):
            self.controller.load_model(
                FIXTURES / "invalid.obj"
            )

        self.assertEqual(self.window.scene.models, [])

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            self.controller.load_model(
                FIXTURES / "missing.obj"
            )

        self.assertEqual(self.window.scene.models, [])

    def test_failed_preparation(self):
        self.mock_prepare.side_effect = ValueError(
            "Ошибка подготовки"
        )

        with self.assertRaises(ValueError):
            self.controller.load_model(
                FIXTURES / "triangle.obj"
            )

        self.assertEqual(self.window.scene.models, [])

    @patch("gui.controller.filedialog.askopenfilename")
    def test_open_model(self, mock_dialog):
        mock_dialog.return_value = str(
            FIXTURES / "triangle.obj"
        )

        self.controller.open_model()

        self.assertEqual(len(self.window.scene.models), 1)

        self.window.refresh_model_list.assert_called_once()

        self.window.set_status.assert_called_once_with(
            "Загружена модель: triangle"
        )

    @patch("gui.controller.filedialog.askopenfilename")
    def test_cancel_open(self, mock_dialog):
        mock_dialog.return_value = ""

        self.controller.open_model()

        self.assertEqual(self.window.scene.models, [])

        self.window.refresh_model_list.assert_not_called()

    @patch("gui.controller.messagebox.showerror")
    @patch("gui.controller.filedialog.askopenfilename")
    def test_open_invalid_file(
        self, mock_dialog, mock_error
    ):
        mock_dialog.return_value = str(
            FIXTURES / "invalid.obj"
        )

        self.controller.open_model()

        mock_error.assert_called_once()

        self.assertEqual(self.window.scene.models, [])

    def test_select_model(self):
        first = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.controller.load_model(
            FIXTURES / "textured_cube.obj"
        )

        self.window.model_list.curselection.return_value = (0,)

        self.controller.select_model()

        self.assertEqual(
            self.window.scene.get_active_model(),
            first
        )

    def test_empty_selection(self):
        model = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.window.model_list.curselection.return_value = ()

        self.controller.select_model()

        self.assertEqual(
            self.window.scene.get_active_model(),
            model
        )

    @patch("gui.controller.messagebox.askyesno")
    def test_remove_model(self, mock_confirm):
        mock_confirm.return_value = True

        self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.controller.remove_model()

        self.assertEqual(self.window.scene.models, [])

        self.assertIsNone(
            self.window.scene.get_active_model()
        )

        self.window.refresh_model_list.assert_called_once()

    @patch("gui.controller.messagebox.askyesno")
    def test_cancel_remove(self, mock_confirm):
        mock_confirm.return_value = False

        self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.controller.remove_model()

        self.assertEqual(len(self.window.scene.models), 1)

    @patch("gui.controller.messagebox.askyesno")
    def test_remove_without_model(self, mock_confirm):
        self.controller.remove_model()

        mock_confirm.assert_not_called()

    @patch("gui.controller.filedialog.asksaveasfilename")
    def test_save_model(self, mock_dialog):
        model = self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        with TemporaryDirectory() as directory:
            path = Path(directory) / "saved.obj"
            mock_dialog.return_value = str(path)

            self.controller.save_model()

            self.assertTrue(path.exists())

            restored = read_obj(path)

        self.assertEqual(restored, model.mesh)

    @patch("gui.controller.write_obj")
    @patch("gui.controller.filedialog.asksaveasfilename")
    def test_cancel_save(self, mock_dialog, mock_writer):
        self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        mock_dialog.return_value = ""

        self.controller.save_model()

        mock_writer.assert_not_called()

    @patch("gui.controller.filedialog.asksaveasfilename")
    def test_save_without_model(self, mock_dialog):
        self.controller.save_model()

        mock_dialog.assert_not_called()

    @patch("gui.controller.messagebox.showerror")
    @patch("gui.controller.write_obj")
    @patch("gui.controller.filedialog.asksaveasfilename")
    def test_save_error(
        self, mock_dialog, mock_writer, mock_error
    ):
        self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        mock_dialog.return_value = "saved.obj"
        mock_writer.side_effect = OSError("Ошибка записи")

        self.controller.save_model()

        mock_error.assert_called_once()

    def test_controls_without_model(self):
        self.controller.update_model_controls()

        self.window.buttons["remove_model"].configure.assert_called_once_with(   
            state="disabled"
        )

    def test_controls_with_model(self):
        self.controller.load_model(
            FIXTURES / "triangle.obj"
        )

        self.controller.update_model_controls()

        self.window.buttons["remove_model"].configure.assert_called_once_with(   
            state="normal"
        )

    def test_bind_events(self):
        self.controller.bind_events()

        self.window.buttons["add_model"].configure.assert_called_once_with(      
            command=self.controller.open_model,
            state="normal"
        )

        self.window.model_list.bind.assert_called_once_with(
            "<<ListboxSelect>>",
            self.controller.select_model
        )

    def test_request_redraw(self):
        self.controller.request_redraw()

        self.window.root.after.assert_called_once_with(
            100,
            self.controller.redraw
        )

    def test_cancel_previous_redraw(self):
        self.controller.redraw_job = "after1"

        self.controller.request_redraw()

        self.window.root.after_cancel.assert_called_once_with(
            "after1"
        )

    def test_redraw(self):
        self.controller.redraw_job = "after1"

        self.controller.redraw()

        self.window.viewport.redraw.assert_called_once()
        self.assertIsNone(self.controller.redraw_job)

    def test_redraw_without_renderer(self):
        self.window.viewport.redraw.side_effect = (
            NotImplementedError
        )

        self.controller.redraw()

        self.window.viewport.clear.assert_called_once()

        self.window.set_status.assert_called_with(
            "Рендер пока не реализован"
        )

    def test_redraw_error(self):
        self.window.viewport.redraw.side_effect = (
            ValueError("Ошибка рендера")
        )

        with patch.object(
            self.controller,
            "show_error"
        ) as show_error:
            self.controller.redraw()

            show_error.assert_called_once()

        self.window.viewport.clear.assert_called_once()


    def set_transform_input(self, scale="2"):
        for key, value in (("translation", "3"), ("rotation", "90"), ("scale", scale)):
            for variable in self.window.transform_vars[key].values():
                variable.get.return_value = value

    def test_apply_transform(self):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        original = deepcopy(model.mesh)
        self.set_transform_input()
        self.controller.apply_transform()
        self.assertEqual(model.transform.translation, Vector3(3, 3, 3))
        self.assertAlmostEqual(model.transform.rotation.x, pi / 2)
        self.assertEqual(model.transform.scale, Vector3(2, 2, 2))
        self.assertEqual(model.mesh, original)
        self.mock_prepare.assert_called_once()
        self.window.root.after.assert_called_once()

    @patch("gui.controller.messagebox.showerror")
    def test_invalid_scale(self, error):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        self.set_transform_input("0")
        self.controller.apply_transform()
        self.assertEqual(model.transform, Transform())
        error.assert_called_once()

    @patch("gui.controller.messagebox.showerror")
    def test_nonfinite_transform(self, error):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        self.set_transform_input("nan")
        self.controller.apply_transform()
        self.assertEqual(model.transform, Transform())
        error.assert_called_once()

    def test_reset_transform(self):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        model.transform.scale = Vector3(2, 3, 4)
        self.controller.reset_transform()
        self.assertEqual(model.transform, Transform())

    def test_refresh_transform_fields(self):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        model.transform.rotation.x = pi / 2
        self.controller.refresh_transform_fields()
        self.window.transform_vars["rotation"]["x"].set.assert_called_with("90.0")

    @patch("gui.controller.write_obj")
    @patch("gui.controller.transform_mesh")
    @patch("gui.controller.filedialog.asksaveasfilename", return_value="saved.obj")
    def test_save_transformed(self, dialog, transform, writer):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        self.controller.save_transformed()
        transform.assert_called_once_with(model.mesh, model.transform)
        writer.assert_called_once_with(transform.return_value, "saved.obj")

    @patch("gui.controller.messagebox.showerror")
    @patch("gui.controller.write_obj")
    @patch("gui.controller.transform_mesh", side_effect=NotImplementedError)
    @patch("gui.controller.filedialog.asksaveasfilename", return_value="saved.obj")
    def test_save_transformed_unavailable(self, dialog, transform, writer, error):
        self.controller.load_model(FIXTURES / "triangle.obj")
        self.controller.save_transformed()
        writer.assert_not_called()
        error.assert_called_once()

    def test_parse_indices(self):
        self.assertEqual(self.controller.parse_indices("1, 3", 3), [0, 2])
        for text in ("0", "4", "abc", "", "1,"):
            with self.assertRaises(ValueError):
                self.controller.parse_indices(text, 3)

    @patch("gui.controller.simpledialog.askstring", return_value="1")
    def test_delete_vertices(self, dialog):
        model = self.controller.load_model(FIXTURES / "textured_cube.obj")
        self.controller.delete_vertices()
        self.assertEqual(len(model.mesh.vertices), 7)
        self.assertEqual(model.mesh, model.render_mesh)
        self.assertIsNot(model.mesh, model.render_mesh)
        self.assertEqual(self.mock_prepare.call_count, 2)

    @patch("gui.controller.messagebox.askyesnocancel", return_value=False)
    @patch("gui.controller.simpledialog.askstring", return_value="1")
    def test_delete_faces(self, dialog, cleanup):
        model = self.controller.load_model(FIXTURES / "textured_cube.obj")
        self.controller.delete_faces()
        self.assertEqual(len(model.mesh.faces), 5)
        self.assertEqual(len(model.mesh.vertices), 8)

    @patch("gui.controller.simpledialog.askstring", return_value=None)
    def test_cancel_geometry_edit(self, dialog):
        model = self.controller.load_model(FIXTURES / "triangle.obj")
        original = model.mesh
        self.controller.delete_vertices()
        self.assertIs(model.mesh, original)
        self.mock_prepare.assert_called_once()

    @patch("gui.controller.messagebox.showerror")
    @patch("gui.controller.simpledialog.askstring", return_value="1")
    def test_edit_preparation_failure(self, dialog, error):
        model = self.controller.load_model(FIXTURES / "textured_cube.obj")
        original = model.mesh
        prepared = model.render_mesh
        self.mock_prepare.side_effect = ValueError("Ошибка")
        self.controller.delete_vertices()
        self.assertIs(model.mesh, original)
        self.assertIs(model.render_mesh, prepared)
        error.assert_called_once()

    @patch("gui.controller.simpledialog.askstring", return_value="1")
    def test_edit_without_renderer(self, dialog):
        model = self.controller.load_model(FIXTURES / "textured_cube.obj")
        self.mock_prepare.side_effect = NotImplementedError
        self.controller.delete_vertices()
        self.assertEqual(len(model.mesh.vertices), 7)
        self.assertIsNone(model.render_mesh)


if __name__ == "__main__":
    unittest.main()
