import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from renderer.texture import load_texture, sample_texture


class TestTexture(unittest.TestCase):
    def setUp(self):
        self.texture = Image.new("RGB", (2, 2))

        self.texture.putpixel((0, 0), (255, 0, 0))
        self.texture.putpixel((1, 0), (0, 255, 0))
        self.texture.putpixel((0, 1), (0, 0, 255))
        self.texture.putpixel((1, 1), (255, 255, 255))

    def test_load_texture(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "texture.png"

            image = Image.new("RGBA", (2, 2), (100, 150, 200, 255))
            image.save(path)

            texture = load_texture(path)

            self.assertEqual(texture.mode, "RGB")
            self.assertEqual(texture.size, (2, 2))
            self.assertEqual(texture.getpixel((0, 0)), (100, 150, 200))

    def test_bottom_left(self):
        self.assertEqual(
            sample_texture(self.texture, 0.0, 0.0),
            (0, 0, 255),
        )

    def test_bottom_right(self):
        self.assertEqual(
            sample_texture(self.texture, 1.0, 0.0),
            (255, 255, 255),
        )

    def test_top_left(self):
        self.assertEqual(
            sample_texture(self.texture, 0.0, 1.0),
            (255, 0, 0),
        )

    def test_top_right(self):
        self.assertEqual(
            sample_texture(self.texture, 1.0, 1.0),
            (0, 255, 0),
        )

    def test_coordinates_below_zero(self):
        self.assertEqual(
            sample_texture(self.texture, -1.0, -1.0),
            (0, 0, 255),
        )

    def test_coordinates_above_one(self):
        self.assertEqual(
            sample_texture(self.texture, 2.0, 2.0),
            (0, 255, 0),
        )

    def test_single_pixel_texture(self):
        texture = Image.new("RGB", (1, 1), (10, 20, 30))

        self.assertEqual(
            sample_texture(texture, 0.5, 0.5),
            (10, 20, 30),
        )

    def test_missing_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing.png"

            with self.assertRaises(FileNotFoundError):
                load_texture(path)


if __name__ == "__main__":
    unittest.main()
