
import unittest

from renderer.framebuffer import FrameBuffer


class TestFrameBuffer(unittest.TestCase):
    def setUp(self):
        self.buffer = FrameBuffer(3, 2)

    def test_initialization(self):
        self.assertEqual(self.buffer.width, 3)
        self.assertEqual(self.buffer.height, 2)
        self.assertEqual(len(self.buffer.pixels), 18)
        self.assertEqual(len(self.buffer.z_buffer), 6)
        self.assertEqual(self.buffer.pixels, bytearray(18))
        self.assertEqual(self.buffer.z_buffer, [float("inf")] * 6)

    def test_clear(self):
        self.buffer.clear((100, 150, 200))

        self.assertEqual(
            self.buffer.pixels,
            bytearray([100, 150, 200] * 6),
        )
        self.assertEqual(self.buffer.z_buffer, [float("inf")] * 6)

    def test_set_pixel(self):
        self.buffer.set_pixel(1, 1, 0.5, (255, 0, 0))

        self.assertEqual(self.buffer.pixels[12:15], bytes([255, 0, 0]))
        self.assertEqual(self.buffer.z_buffer[4], 0.5)

    def test_closer_pixel(self):
        self.buffer.set_pixel(1, 1, 0.8, (255, 0, 0))
        self.buffer.set_pixel(1, 1, 0.2, (0, 255, 0))

        self.assertEqual(self.buffer.pixels[12:15], bytes([0, 255, 0]))
        self.assertEqual(self.buffer.z_buffer[4], 0.2)

    def test_farther_pixel(self):
        self.buffer.set_pixel(1, 1, 0.2, (255, 0, 0))
        self.buffer.set_pixel(1, 1, 0.8, (0, 255, 0))

        self.assertEqual(self.buffer.pixels[12:15], bytes([255, 0, 0]))
        self.assertEqual(self.buffer.z_buffer[4], 0.2)

    def test_equal_depth(self):
        self.buffer.set_pixel(1, 1, 0.5, (255, 0, 0))
        self.buffer.set_pixel(1, 1, 0.5, (0, 255, 0))

        self.assertEqual(self.buffer.pixels[12:15], bytes([255, 0, 0]))
        self.assertEqual(self.buffer.z_buffer[4], 0.5)

    def test_out_of_bounds(self):
        coordinates = [(-1, 0), (0, -1), (3, 0), (0, 2)]

        for x, y in coordinates:
            self.buffer.set_pixel(x, y, 0.1, (255, 0, 0))

        self.assertEqual(self.buffer.pixels, bytearray(18))
        self.assertEqual(self.buffer.z_buffer, [float("inf")] * 6)

    def test_clear_after_drawing(self):
        self.buffer.set_pixel(1, 1, 0.2, (255, 0, 0))
        self.buffer.clear((10, 20, 30))

        self.assertEqual(
            self.buffer.pixels,
            bytearray([10, 20, 30] * 6),
        )
        self.assertEqual(self.buffer.z_buffer, [float("inf")] * 6)

    def test_to_image(self):
        self.buffer.set_pixel(1, 1, 0.5, (255, 0, 0))
        image = self.buffer.to_image()

        self.assertEqual(image.size, (3, 2))
        self.assertEqual(image.mode, "RGB")
        self.assertEqual(image.getpixel((1, 1)), (255, 0, 0))
        self.assertEqual(image.getpixel((0, 0)), (0, 0, 0))


if __name__ == "__main__":
    unittest.main()
