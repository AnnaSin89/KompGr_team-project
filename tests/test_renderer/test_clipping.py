
import unittest

from math3d.vectors import Vector2, Vector3, Vector4
from renderer.clipping import (
    ClipVertex,
    clip_triangle,
    interpolate_vertex,
)


def make_vertex(x, y, z=0.0, w=1.0, uv=None):
    return ClipVertex(
        position=Vector4(x, y, z, w),
        uv=uv,
        normal=Vector3(0, 0, 1),
    )


class TestClipping(unittest.TestCase):
    def assert_inside(self, triangles):
        for triangle in triangles:
            for vertex in triangle:
                p = vertex.position

                self.assertGreater(p.w, 0)

                for coordinate in (p.x, p.y, p.z):
                    self.assertGreaterEqual(
                        coordinate, -p.w - 1e-9
                    )
                    self.assertLessEqual(
                        coordinate, p.w + 1e-9
                    )

    def test_triangle_inside(self):
        v0 = make_vertex(-0.5, -0.5)
        v1 = make_vertex(0.5, -0.5)
        v2 = make_vertex(0.0, 0.5)

        result = clip_triangle(v0, v1, v2)

        self.assertEqual(result, [(v0, v1, v2)])

    def test_triangle_outside(self):
        result = clip_triangle(
            make_vertex(2, 0),
            make_vertex(3, 0),
            make_vertex(2, 1),
        )

        self.assertEqual(result, [])

    def test_right_plane(self):
        result = clip_triangle(
            make_vertex(0, -0.5),
            make_vertex(2, 0),
            make_vertex(0, 0.5),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_left_plane(self):
        result = clip_triangle(
            make_vertex(0, -0.5),
            make_vertex(-2, 0),
            make_vertex(0, 0.5),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_top_plane(self):
        result = clip_triangle(
            make_vertex(-0.5, 0),
            make_vertex(0.5, 0),
            make_vertex(0, 2),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_bottom_plane(self):
        result = clip_triangle(
            make_vertex(-0.5, 0),
            make_vertex(0.5, 0),
            make_vertex(0, -2),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_near_plane(self):
        result = clip_triangle(
            make_vertex(-0.5, -0.5, 0),
            make_vertex(0.5, -0.5, 0),
            make_vertex(0, 0.5, -2),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_far_plane(self):
        result = clip_triangle(
            make_vertex(-0.5, -0.5, 0),
            make_vertex(0.5, -0.5, 0),
            make_vertex(0, 0.5, 2),
        )

        self.assertEqual(len(result), 2)
        self.assert_inside(result)

    def test_behind_camera(self):
        result = clip_triangle(
            make_vertex(-0.5, -0.5, w=-1),
            make_vertex(0.5, -0.5, w=-1),
            make_vertex(0, 0.5, w=-1),
        )

        self.assertEqual(result, [])

    def test_crossing_camera_plane(self):
        result = clip_triangle(
            make_vertex(-0.5, -0.5, w=1),
            make_vertex(0.5, -0.5, w=1),
            make_vertex(0, 0.5, w=-1),
        )

        self.assertTrue(result)
        self.assert_inside(result)

    def test_interpolate_position(self):
        a = make_vertex(0, 0, 0, 1)
        b = make_vertex(2, 4, 6, 3)

        result = interpolate_vertex(a, b, 0.5)

        self.assertEqual(
            result.position, Vector4(1, 2, 3, 2)
        )

    def test_interpolate_uv(self):
        a = make_vertex(0, 0, uv=Vector2(0, 0))
        b = make_vertex(2, 0, uv=Vector2(1, 1))

        result = interpolate_vertex(a, b, 0.5)

        self.assertEqual(result.uv, Vector2(0.5, 0.5))

    def test_interpolate_normal(self):
        a = make_vertex(0, 0)
        b = make_vertex(1, 0)

        a.normal = Vector3(1, 0, 0)
        b.normal = Vector3(0, 1, 0)

        result = interpolate_vertex(a, b, 0.5)

        self.assertEqual(
            result.normal, Vector3(0.5, 0.5, 0)
        )

    def test_missing_uv(self):
        a = make_vertex(0, 0)
        b = make_vertex(1, 0, uv=Vector2(1, 1))

        result = interpolate_vertex(a, b, 0.5)

        self.assertIsNone(result.uv)


if __name__ == "__main__":
    unittest.main()
