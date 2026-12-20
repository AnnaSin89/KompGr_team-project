import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from core.mesh import Face, Mesh
from math3d.vectors import Vector2, Vector3
from model_io.mesh_editor import remove_vertices, remove_faces
from model_io.obj_reader import read_obj
from model_io.obj_writer import write_obj


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class MeshEditorTest(unittest.TestCase):

    def _create_mesh(self) -> Mesh:
        return Mesh(
            vertices=[
                Vector3(0, 0, 0),
                Vector3(1, 0, 0),
                Vector3(1, 1, 0),
                Vector3(0, 1, 0),
            ],
            texture_vertices=[
                Vector2(0, 0),
                Vector2(1, 0),
                Vector2(1, 1),
                Vector2(0, 1),
            ],
            normals=[
                Vector3(0, 0, 1),
            ],
            faces=[
                Face(
                    [0, 1, 2],
                    [0, 1, 2],
                    [0, 0, 0]
                ),
                Face(
                    [0, 2, 3],
                    [0, 2, 3],
                    [0, 0, 0]
                ),
            ],
        )

    def test_remove_vertex(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [3])

        self.assertEqual(len(result.vertices), 3)
        self.assertEqual(len(result.faces), 1)
        self.assertEqual(
            result.faces[0].vertex_indices,
            [0, 1, 2]
        )

    def test_remove_shared_vertex(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [0])

        self.assertEqual(len(result.vertices), 3)
        self.assertEqual(result.faces, [])

    def test_reindex_vertices(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [1])

        self.assertEqual(
            result.vertices,
            [
                mesh.vertices[0],
                mesh.vertices[2],
                mesh.vertices[3],
            ]
        )

        self.assertEqual(
            result.faces[0].vertex_indices,
            [0, 1, 2]
        )

    def test_preserve_texture_and_normal_indices(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [1])

        self.assertEqual(
            result.faces[0].texture_indices,
            [0, 2, 3]
        )
        self.assertEqual(
            result.faces[0].normal_indices,
            [0, 0, 0]
        )

        self.assertEqual(
            result.texture_vertices,
            mesh.texture_vertices
        )
        self.assertEqual(result.normals, mesh.normals)

    def test_remove_multiple_vertices(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [1, 3])

        self.assertEqual(
            result.vertices,
            [mesh.vertices[0], mesh.vertices[2]]
        )
        self.assertEqual(result.faces, [])

    def test_duplicate_vertex_indices(self):
        mesh = self._create_mesh()

        first = remove_vertices(mesh, [1])
        second = remove_vertices(mesh, [1, 1, 1])

        self.assertEqual(first, second)

    def test_remove_all_vertices(self):
        mesh = self._create_mesh()

        result = remove_vertices(mesh, [0, 1, 2, 3])

        self.assertEqual(result.vertices, [])
        self.assertEqual(result.faces, [])

    def test_remove_face_keep_unused_vertices(self):
        mesh = self._create_mesh()

        result = remove_faces(mesh, [0])

        self.assertEqual(len(result.vertices), 4)
        self.assertEqual(len(result.faces), 1)

        self.assertEqual(
            result.faces[0].vertex_indices,
            [0, 2, 3]
        )

    def test_remove_face_and_unused_vertices(self):
        mesh = self._create_mesh()

        result = remove_faces(
            mesh, [0], remove_unused=True
        )

        self.assertEqual(len(result.vertices), 3)
        self.assertEqual(len(result.faces), 1)

        self.assertEqual(
            result.faces[0].vertex_indices,
            [0, 1, 2]
        )

        self.assertEqual(
            result.faces[0].texture_indices,
            [0, 2, 3]
        )

    def test_remove_all_faces_keep_vertices(self):
        mesh = self._create_mesh()

        result = remove_faces(mesh, [0, 1])

        self.assertEqual(len(result.vertices), 4)
        self.assertEqual(result.faces, [])

    def test_remove_all_faces_and_vertices(self):
        mesh = self._create_mesh()

        result = remove_faces(
            mesh, [0, 1], remove_unused=True
        )

        self.assertEqual(result.vertices, [])
        self.assertEqual(result.faces, [])

    def test_duplicate_face_indices(self):
        mesh = self._create_mesh()

        first = remove_faces(mesh, [0])
        second = remove_faces(mesh, [0, 0, 0])

        self.assertEqual(first, second)

    def test_invalid_vertex_indices(self):
        mesh = self._create_mesh()
        original = deepcopy(mesh)

        for indices in [[-1], [4], [0, 10], [1.5]]:
            with self.subTest(indices=indices):
                with self.assertRaises(ValueError):
                    remove_vertices(mesh, indices)

        self.assertEqual(mesh, original)

    def test_invalid_face_indices(self):
        mesh = self._create_mesh()
        original = deepcopy(mesh)

        for indices in [[-1], [2], [0, 10], [1.5]]:
            with self.subTest(indices=indices):
                with self.assertRaises(ValueError):
                    remove_faces(mesh, indices)

        self.assertEqual(mesh, original)

    def test_empty_indices(self):
        mesh = self._create_mesh()

        first = remove_vertices(mesh, [])
        second = remove_faces(mesh, [])

        self.assertEqual(first, mesh)
        self.assertEqual(second, mesh)

        self.assertIsNot(first, mesh)
        self.assertIsNot(second, mesh)

    def test_empty_mesh(self):
        mesh = Mesh()

        self.assertEqual(
            remove_vertices(mesh, []),
            Mesh()
        )

        self.assertEqual(
            remove_faces(mesh, [], remove_unused=True),
            Mesh()
        )

    def test_original_mesh_not_modified(self):
        mesh = self._create_mesh()
        original = deepcopy(mesh)

        remove_vertices(mesh, [1])
        remove_faces(mesh, [0], remove_unused=True)

        self.assertEqual(mesh, original)

    def test_independent_geometry(self):
        mesh = self._create_mesh()
        original = deepcopy(mesh)

        results = [
            remove_vertices(mesh, [1]),
            remove_faces(mesh, [0], remove_unused=True),
        ]

        for result in results:
            result.vertices[0].x = 100
            result.texture_vertices[0].x = 100
            result.normals[0].z = 100

            result.faces[0].vertex_indices[0] = 100
            result.faces[0].texture_indices[0] = 100
            result.faces[0].normal_indices[0] = 100

            self.assertEqual(mesh, original)

    def test_remove_existing_unused_vertex(self):
        mesh = self._create_mesh()
        mesh.vertices.append(Vector3(5, 5, 5))

        result = remove_faces(
            mesh, [], remove_unused=True
        )

        self.assertEqual(len(result.vertices), 4)
        self.assertEqual(result.faces, mesh.faces)

    def test_edit_and_save_obj(self):
        mesh = read_obj(FIXTURES / "textured_cube.obj")

        edited = remove_vertices(mesh, [0])

        self.assertEqual(len(edited.vertices), 7)
        self.assertEqual(len(edited.faces), 3)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "edited.obj"

            write_obj(edited, path)
            restored = read_obj(path)

        self.assertEqual(edited, restored)
