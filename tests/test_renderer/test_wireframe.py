
import unittest

from math3d.vectors import Vector3
from renderer.framebuffer import FrameBuffer
from renderer.rasterizer import (
    RasterVertex,
    draw_line,
    draw_triangle_wireframe,
    rasterize_triangle,
)


def make_vertex(x, y, z=0.5):
    return RasterVertex(
        position=Vector3(x, y, z),
        uv=None,
        normal=Vector3(0, 0, 1),
        inv_w=1.0,
    )


class TestWireframe(unittest.TestCase):
    def setUp(self):
        self.buffer = FrameBuffer(8, 8)
        self.white = (255, 255, 255)

    def test_horizontal_line(self):
        draw_line(
            self.buffer,
            make_vertex(1, 2),
            make_vertex(5, 2),
            self.white,
        )

        image = self.buffer.to_image()

        for x in range(1, 6):
            self.assertEqual(image.getpixel((x, 2)), self.white)

    def test_vertical_line(self):
        draw_line(
            self.buffer,
            make_vertex(2, 1),
            make_vertex(2, 5),
            self.white,
        )

        image = self.buffer.to_image()

        for y in range(1, 6):
            self.assertEqual(image.getpixel((2, y)), self.white)

    def test_diagonal_line(self):
        draw_line(
            self.buffer,
            make_vertex(1, 1),
            make_vertex(5, 5),
            self.white,
        )

        image = self.buffer.to_image()

        for i in range(1, 6):
            self.assertEqual(image.getpixel((i, i)), self.white)

    def test_single_point(self):
        draw_line(
            self.buffer,
            make_vertex(3, 3),
            make_vertex(3, 3),
            self.white,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((3, 3)),
            self.white,
        )

    def test_line_outside_screen(self):
        draw_line(
            self.buffer,
            make_vertex(-3, 2),
            make_vertex(3, 2),
            self.white,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((0, 2)),
            self.white,
        )

    def test_triangle_wireframe(self):
        draw_triangle_wireframe(
            self.buffer,
            make_vertex(1, 1),
            make_vertex(5, 1),
            make_vertex(1, 5),
            self.white,
        )

        image = self.buffer.to_image()

        self.assertEqual(image.getpixel((3, 1)), self.white)
        self.assertEqual(image.getpixel((1, 3)), self.white)
        self.assertEqual(image.getpixel((3, 3)), self.white)
        self.assertEqual(image.getpixel((2, 2)), (0, 0, 0))

    def test_wireframe_over_fill(self):
        v0 = make_vertex(1, 1)
        v1 = make_vertex(5, 1)
        v2 = make_vertex(1, 5)

        rasterize_triangle(
            self.buffer, v0, v1, v2, (255, 0, 0)
        )

        draw_triangle_wireframe(
            self.buffer, v0, v1, v2, self.white
        )

        image = self.buffer.to_image()

        self.assertEqual(image.getpixel((3, 1)), self.white)
        self.assertEqual(image.getpixel((2, 2)), (255, 0, 0))

    def test_hidden_line(self):
        self.buffer.set_pixel(3, 2, 0.1, (255, 0, 0))

        draw_line(
            self.buffer,
            make_vertex(1, 2, 0.8),
            make_vertex(5, 2, 0.8),
            self.white,
        )

        self.assertEqual(
            self.buffer.to_image().getpixel((3, 2)),
            (255, 0, 0),
        )


if __name__ == "__main__":
    unittest.main()
