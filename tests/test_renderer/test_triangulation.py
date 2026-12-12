import unittest

from core.mesh import Face, Mesh
from math3d.vectors import Vector2, Vector3
from renderer.triangulation import triangulate


class TriangulationTest(unittest.TestCase):

    def setUp(self):
        self.mesh = Mesh(
            vertices=[
                Vector3(0, 0, 0),
                Vector3(2, 0, 0),
                Vector3(2, 2, 0),
                Vector3(0, 2, 0),
            ],
            texture_vertices=[
                Vector2(0, 0),
                Vector2(1, 0),
                Vector2(1, 1),
                Vector2(0, 1),
            ],
            normals=[
                Vector3(0, 0, 1),
                Vector3(0, 0, 1),
                Vector3(0, 0, 1),
                Vector3(0, 0, 1),
            ],
            faces=[
                Face(
                    vertex_indices=[0, 1, 2, 3],
                    texture_indices=[3, 2, 1, 0],
                    normal_indices=[1, 2, 3, 0],
                )
            ],
        )

    def test_triangle(self):
        self.mesh.faces = [
            Face(
                vertex_indices=[0, 1, 2],
                texture_indices=[0, 1, 2],
                normal_indices=[0, 1, 2],
            )
        ]

        result = triangulate(self.mesh)

        self.assertEqual(len(result.faces), 1)
        self.assertEqual(result.faces[0].vertex_indices, [0, 1, 2])

    def test_quad(self):
        result = triangulate(self.mesh)

        self.assertEqual(len(result.faces), 2)
        self.assertEqual(result.faces[0].vertex_indices, [0, 1, 2])
        self.assertEqual(result.faces[1].vertex_indices, [0, 2, 3])

    def test_pentagon(self):
        self.mesh.vertices.append(Vector3(-1, 1, 0))
        self.mesh.faces = [
            Face(
                vertex_indices=[0, 1, 2, 3, 4],
                texture_indices=[None] * 5,
                normal_indices=[None] * 5,
            )
        ]

        result = triangulate(self.mesh)

        self.assertEqual(len(result.faces), 3)
        self.assertEqual(result.faces[0].vertex_indices, [0, 1, 2])
        self.assertEqual(result.faces[1].vertex_indices, [0, 2, 3])
        self.assertEqual(result.faces[2].vertex_indices, [0, 3, 4])

    def test_texture_indices(self):
        result = triangulate(self.mesh)

        self.assertEqual(result.faces[0].texture_indices, [3, 2, 1])
        self.assertEqual(result.faces[1].texture_indices, [3, 1, 0])

    def test_normal_indices(self):
        result = triangulate(self.mesh)

        self.assertEqual(result.faces[0].normal_indices, [1, 2, 3])
        self.assertEqual(result.faces[1].normal_indices, [1, 3, 0])

    def test_missing_indices(self):
        self.mesh.faces[0].texture_indices = [None, 1, None, 3]
        self.mesh.faces[0].normal_indices = [None] * 4

        result = triangulate(self.mesh)

        self.assertEqual(result.faces[0].texture_indices, [None, 1, None])
        self.assertEqual(result.faces[1].texture_indices, [None, None, 3])

        for face in result.faces:
            self.assertEqual(face.normal_indices, [None] * 3)

    def test_original_mesh_unchanged(self):
        triangulate(self.mesh)

        self.assertEqual(len(self.mesh.faces), 1)
        self.assertEqual(self.mesh.faces[0].vertex_indices, [0, 1, 2, 3])
        self.assertEqual(self.mesh.faces[0].texture_indices, [3, 2, 1, 0])
        self.assertEqual(self.mesh.faces[0].normal_indices, [1, 2, 3, 0])

    def test_independent_copy(self):
        result = triangulate(self.mesh)

        self.assertIsNot(result, self.mesh)
        self.assertEqual(result.vertices, self.mesh.vertices)
        self.assertEqual(result.texture_vertices, self.mesh.texture_vertices)
        self.assertEqual(result.normals, self.mesh.normals)

        self.assertIsNot(result.vertices, self.mesh.vertices)
        self.assertIsNot(result.texture_vertices, self.mesh.texture_vertices)
        self.assertIsNot(result.normals, self.mesh.normals)

        self.assertIsNot(result.vertices[0], self.mesh.vertices[0])
        self.assertIsNot(result.texture_vertices[0], self.mesh.texture_vertices[0])
        self.assertIsNot(result.normals[0], self.mesh.normals[0])

        result.faces[0].vertex_indices[0] = 3

        self.assertEqual(self.mesh.faces[0].vertex_indices[0], 0)
        self.assertEqual(result.faces[1].vertex_indices[0], 0)

    def test_empty_mesh(self):
        mesh = Mesh()

        result = triangulate(mesh)

        self.assertEqual(result.faces, [])
        self.assertEqual(result.vertices, [])
        self.assertIsNot(result, mesh)


if __name__ == "__main__":
    unittest.main()
