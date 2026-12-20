import unittest
from unittest.mock import Mock, patch

from PIL import Image

from core.scene import Scene
from core.render_settings import RenderSettings
from gui.viewport import Viewport


class ViewportTest(unittest.TestCase):

    def setUp(self):
        self.canvas = Mock()

        self.canvas.winfo_width.return_value = 640
        self.canvas.winfo_height.return_value = 480
        self.canvas.create_image.return_value = 1

        self.scene = Scene()
        self.settings = RenderSettings()

        self.viewport = Viewport(
            self.canvas,
            self.scene,
            self.settings
        )

        self.image = Image.new(
            "RGB",
            (640, 480),
            (180, 180, 180)
        )

    def test_initial_state(self):
        self.assertIsNone(self.viewport.photo)
        self.assertIsNone(self.viewport.image_id)

    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_show_image(self, photo_image):
        self.viewport.show_image(self.image)

        photo_image.assert_called_once_with(
            self.image,
            master=self.canvas
        )

        self.canvas.create_image.assert_called_once_with(
            0,
            0,
            anchor="nw",
            image=photo_image.return_value
        )

        self.assertEqual(
            self.viewport.image_id,
            1
        )

        self.assertIs(
            self.viewport.photo,
            photo_image.return_value
        )

    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_update_existing_image(self, photo_image):
        self.viewport.show_image(self.image)
        self.viewport.show_image(self.image)

        self.canvas.create_image.assert_called_once()

        self.canvas.itemconfigure.assert_called_once_with(
            1,
            image=photo_image.return_value
        )

    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_clear(self, photo_image):
        self.viewport.show_image(self.image)
        self.viewport.clear()

        self.canvas.delete.assert_called_once_with(1)

        self.assertIsNone(self.viewport.image_id)
        self.assertIsNone(self.viewport.photo)

    def test_clear_empty_viewport(self):
        self.viewport.clear()

        self.canvas.delete.assert_not_called()

    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_show_image_after_clear(self, photo_image):
        self.viewport.show_image(self.image)
        self.viewport.clear()
        self.viewport.show_image(self.image)

        self.assertEqual(
            self.canvas.create_image.call_count,
            2
        )

    @patch("gui.viewport.render")
    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_redraw(self, photo_image, render_mock):
        render_mock.return_value = self.image

        result = self.viewport.redraw()

        render_mock.assert_called_once_with(
            self.scene,
            self.settings,
            640,
            480
        )

        self.assertTrue(result)
        self.canvas.create_image.assert_called_once()

    @patch("gui.viewport.render")
    @patch("gui.viewport.ImageTk.PhotoImage")
    def test_redraw_after_resize(
        self,
        photo_image,
        render_mock
    ):
        self.canvas.winfo_width.return_value = 800
        self.canvas.winfo_height.return_value = 600

        render_mock.return_value = Image.new(
            "RGB",
            (800, 600)
        )

        self.viewport.redraw()

        render_mock.assert_called_once_with(
            self.scene,
            self.settings,
            800,
            600
        )

    @patch("gui.viewport.render")
    def test_invalid_width(self, render_mock):
        self.canvas.winfo_width.return_value = 1

        result = self.viewport.redraw()

        self.assertFalse(result)
        render_mock.assert_not_called()

    @patch("gui.viewport.render")
    def test_invalid_height(self, render_mock):
        self.canvas.winfo_height.return_value = 0

        result = self.viewport.redraw()

        self.assertFalse(result)
        render_mock.assert_not_called()

    @patch("gui.viewport.render")
    def test_renderer_not_implemented(self, render_mock):
        render_mock.side_effect = NotImplementedError

        with self.assertRaises(NotImplementedError):
            self.viewport.redraw()

        self.canvas.create_image.assert_not_called()

    @patch("gui.viewport.render")
    def test_render_error(self, render_mock):
        render_mock.side_effect = ValueError(
            "Ошибка рендера"
        )

        with self.assertRaises(ValueError):
            self.viewport.redraw()

        self.canvas.create_image.assert_not_called()


if __name__ == "__main__":
    unittest.main()