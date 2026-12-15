
import unittest

from PIL import Image

from math3d.vectors import Vector2, Vector3
from renderer.framebuffer import FrameBuffer
from renderer.rasterizer import RasterVertex, rasterize_triangle


def make_vertex(x, y, z=0.5, uv=None, inv_w=1.0):
    return RasterVertex(
        position=Vector3(x, y, z),
        uv=uv,
        normal=Vector3(0, 0, 1),
        inv_w=inv_w,
    )


class TestRasterizer(unittest.TestCase):
    def setUp(self):
        self.buffer = FrameBuffer(8, 8)
        self.red = (255, 0, 0)
        self.green = (0, 255, 0)

        self.v0 = make_vertex(1, 1)
        self.v1 = make_vertex(5, 1)
        self.v2 = make_vertex(1, 5)

    def test_triangle_fill(self):
        rasterize_triangle(
            self.buffer, self.v0, self.v1, self.v2, self.red
        )

        image = self.buffer.to_image()

        self.assertEqual(image.getpixel((2, 2)), self.red)
        self.assertEqual(image.getpixel((7, 7)), (0, 0, 0))

    def test_reversed_vertex_order(self):
        rasterize_triangle(
            self.buffer, self.v2, self.v1, self.v0, self.red
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((2, 2)),
            self.red,
        )

    def test_degenerate_triangle(self):
        rasterize_triangle(
            self.buffer,
            make_vertex(1, 1),
            make_vertex(2, 2),
            make_vertex(3, 3),
            self.red,
        )

        self.assertEqual(self.buffer.pixels, bytearray(8 * 8 * 3))

    def test_partially_outside_screen(self):
        rasterize_triangle(
            self.buffer,
            make_vertex(-3, -3),
            make_vertex(5, 0),
            make_vertex(0, 5),
            self.red,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((0, 0)),
            self.red,
        )

    def test_outside_screen(self):
        rasterize_triangle(
            self.buffer,
            make_vertex(10, 10),
            make_vertex(15, 10),
            make_vertex(10, 15),
            self.red,
        )

        self.assertEqual(self.buffer.pixels, bytearray(8 * 8 * 3))

    def test_depth_interpolation(self):
        rasterize_triangle(
            self.buffer,
            make_vertex(1, 1, 0.0),
            make_vertex(5, 1, 0.8),
            make_vertex(1, 5, 0.4),
            self.red,
        )

        index = 2 * self.buffer.width + 2
        self.assertAlmostEqual(self.buffer.z_buffer[index], 0.3)

    def test_overlapping_triangles(self):
        for depths in [(0.8, 0.2), (0.2, 0.8)]:
            self.buffer.clear((0, 0, 0))

            for z in depths:
                color = self.green if z == 0.2 else self.red

                rasterize_triangle(
                    self.buffer,
                    make_vertex(1, 1, z),
                    make_vertex(5, 1, z),
                    make_vertex(1, 5, z),
                    color,
                )

            self.assertEqual(
                self.buffer.to_image().getpixel((2, 2)),
                self.green,
            )

    def test_texture(self):
        texture = Image.new("RGB", (2, 2), self.green)

        rasterize_triangle(
            self.buffer,
            make_vertex(1, 1, uv=Vector2(0, 0)),
            make_vertex(5, 1, uv=Vector2(1, 0)),
            make_vertex(1, 5, uv=Vector2(0, 1)),
            self.red,
            texture,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((2, 2)),
            self.green,
        )

    def test_missing_uv(self):
        texture = Image.new("RGB", (2, 2), self.green)

        rasterize_triangle(
            self.buffer,
            self.v0,
            self.v1,
            self.v2,
            self.red,
            texture,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((2, 2)),
            self.red,
        )

    def test_perspective_correct_uv(self):
        texture = Image.new("RGB", (5, 1), self.red)
        texture.putpixel((3, 0), self.green)

        rasterize_triangle(
            self.buffer,
            make_vertex(1, 1, uv=Vector2(0, 0), inv_w=1.0),
            make_vertex(5, 1, uv=Vector2(1, 0), inv_w=3.0),
            make_vertex(1, 5, uv=Vector2(0, 0), inv_w=1.0),
            self.red,
            texture,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((3, 1)),
            self.green,
        )


if __name__ == "__main__":
    unittest.main()
