import importlib
import unittest


class ImportTest(unittest.TestCase):
    def test_imports(self):
        modules = [
            "core.mesh", "core.model", "core.scene", "core.camera", "core.transform",
            "core.render_settings", "math3d.vectors", "math3d.matrices", "math3d.transforms",
            "math3d.conveyor", "math3d.camera_controller", "model_io.obj_reader",
            "model_io.obj_writer", "model_io.mesh_editor", "renderer.render_engine",
            "renderer.triangulation", "renderer.normals", "renderer.rasterizer",
            "renderer.framebuffer", "renderer.texture", "renderer.lighting",
            "renderer.camera_manager", "gui.main_window", "gui.controller", "gui.viewport", "main",
        ]
        for name in modules:
            with self.subTest(module=name):
                importlib.import_module(name)
