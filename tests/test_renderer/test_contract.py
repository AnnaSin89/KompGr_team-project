import unittest
from pathlib import Path
from PIL import Image
from core.render_settings import RenderSettings
from renderer.rasterizer import RasterVertex
from math3d.vectors import Vector3


class RendererContractTest(unittest.TestCase):
    def test_independent_settings(self):
        a, b = RenderSettings(), RenderSettings()
        a.use_texture = True
        self.assertFalse(a.use_lighting)
        self.assertFalse(b.use_texture)

    def test_raster_vertex(self):
        v = RasterVertex(Vector3(5, 6, 0.2), None, Vector3(0, 0, 1), 0.5)
        self.assertEqual(v.inv_w, 0.5)
        self.assertIsNone(v.uv)

    def test_texture_fixture(self):
        path = Path(__file__).resolve().parents[1] / "fixtures" / "checkerboard.png"
        with Image.open(path) as image:
            self.assertEqual(image.mode, "RGB")
            self.assertEqual(image.size, (16, 16))
