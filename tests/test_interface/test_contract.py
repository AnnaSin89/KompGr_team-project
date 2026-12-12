import unittest
from core.mesh import Face, Mesh
from core.model import Model
from core.scene import Scene
from math3d.vectors import Vector3


class InterfaceContractTest(unittest.TestCase):
    def test_mesh_fields(self):
        face = Face([0, 1, 2], [None] * 3, [None] * 3)
        mesh = Mesh(vertices=[Vector3(0, 0, 0), Vector3(1, 0, 0), Vector3(0, 1, 0)], faces=[face])
        self.assertEqual(len(mesh.faces[0].texture_indices), 3)

    def test_independent_defaults(self):
        a, b = Mesh(), Mesh()
        self.assertIsNot(a.vertices, b.vertices)
        self.assertIsNot(a.faces, b.faces)
        m1, m2 = Model(0, "A", a), Model(1, "B", b)
        self.assertIsNot(m1.transform, m2.transform)
        self.assertIsNone(m1.render_mesh)

    def test_default_scene(self):
        a, b = Scene(), Scene()
        self.assertEqual(len(a.cameras), 1)
        self.assertEqual(a.cameras[0].id, a.active_camera_id)
        self.assertIsNone(a.active_model_id)
        self.assertIsNot(a.cameras[0], b.cameras[0])
        self.assertIsNot(a.models, b.models)
