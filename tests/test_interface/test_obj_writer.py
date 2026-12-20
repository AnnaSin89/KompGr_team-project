
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from core.mesh import Face, Mesh
from math3d.vectors import Vector2, Vector3
from model_io.obj_reader import read_obj
from model_io.obj_writer import write_obj


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class ObjWriterTest(unittest.TestCase):

    def _create_mesh(self) -> Mesh:
        return Mesh(
            vertices=[
                Vector3(0, 0, 0),
                Vector3(1, 0, 0),
                Vector3(0, 1, 0),
            ],
            texture_vertices=[
                Vector2(0, 0),
                Vector2(1, 0),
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
            ],
        )

    def _write_to_text(self, mesh: Mesh) -> str:
        with TemporaryDirectory() as directory:
            path = Path(directory) / "model.obj"
            write_obj(mesh, path)
            return path.read_text(encoding="utf-8")

    def test_write_coordinates(self):
        mesh = self._create_mesh()
        lines = self._write_to_text(mesh).splitlines()

        self.assertIn("v 0 0 0", lines)
        self.assertIn("v 1 0 0", lines)
        self.assertIn("v 0 1 0", lines)

        self.assertIn("vt 0 0", lines)
        self.assertIn("vt 1 0", lines)
        self.assertIn("vt 0 1", lines)

        self.assertIn("vn 0 0 1", lines)

    def test_face_formats(self):
        mesh = self._create_mesh()

        mesh.faces = [
            Face([0, 1, 2], [None] * 3, [None] * 3),
            Face([0, 1, 2], [0, 1, 2], [None] * 3),
            Face([0, 1, 2], [None] * 3, [0, 0, 0]),
            Face([0, 1, 2], [0, 1, 2], [0, 0, 0]),
        ]

        lines = self._write_to_text(mesh).splitlines()

        faces = [
            line for line in lines
            if line.startswith("f ")
        ]

        self.assertEqual(
            faces,
            [
                "f 1 2 3",
                "f 1/1 2/2 3/3",
                "f 1//1 2//1 3//1",
                "f 1/1/1 2/2/1 3/3/1",
            ]
        )

    def test_mixed_face_attributes(self):
        mesh = self._create_mesh()

        mesh.faces = [
            Face(
                [0, 1, 2],
                [None, 1, 2],
                [0, None, 0]
            )
        ]

        lines = self._write_to_text(mesh).splitlines()

        self.assertIn("f 1//1 2/2 3/3/1", lines)

    def test_round_trip_triangle(self):
        mesh = read_obj(FIXTURES / "triangle.obj")

        with TemporaryDirectory() as directory:
            path = Path(directory) / "triangle.obj"

            write_obj(mesh, path)
            restored = read_obj(path)

        self.assertEqual(mesh, restored)

    def test_round_trip_textured_cube(self):
        mesh = read_obj(FIXTURES / "textured_cube.obj")

        with TemporaryDirectory() as directory:
            path = Path(directory) / "cube.obj"

            write_obj(mesh, path)
            restored = read_obj(path)

        self.assertEqual(mesh, restored)

        for face in restored.faces:
            self.assertEqual(len(face.vertex_indices), 4)

    def test_round_trip_with_normals(self):
        mesh = self._create_mesh()

        with TemporaryDirectory() as directory:
            path = Path(directory) / "model.obj"

            write_obj(mesh, path)
            restored = read_obj(path)

        self.assertEqual(mesh, restored)

    def test_mesh_not_modified(self):
        mesh = self._create_mesh()
        original = deepcopy(mesh)

        self._write_to_text(mesh)

        self.assertEqual(mesh, original)

    def test_empty_mesh(self):
        with self.assertRaisesRegex(
            ValueError, "не содержит вершин"
        ):
            self._write_to_text(Mesh())

    def test_missing_faces(self):
        mesh = self._create_mesh()
        mesh.faces = []

        with self.assertRaisesRegex(
            ValueError, "не содержит полигонов"
        ):
            self._write_to_text(mesh)

    def test_invalid_indices(self):
        invalid_faces = [
            Face([-1, 1, 2], [0, 1, 2], [0, 0, 0]),
            Face([0, 1, 3], [0, 1, 2], [0, 0, 0]),
            Face([0, 1, 2], [-1, 1, 2], [0, 0, 0]),
            Face([0, 1, 2], [0, 1, 3], [0, 0, 0]),
            Face([0, 1, 2], [0, 1, 2], [-1, 0, 0]),
            Face([0, 1, 2], [0, 1, 2], [1, 0, 0]),
        ]

        for face in invalid_faces:
            with self.subTest(face=face):
                mesh = self._create_mesh()
                mesh.faces = [face]

                with self.assertRaises(ValueError):
                    self._write_to_text(mesh)

    def test_invalid_faces(self):
        invalid_faces = [
            Face([0, 1], [0, 1], [0, 0]),
            Face([0, 1, 2], [0, 1], [0, 0, 0]),
            Face([0, 1, 2], [0, 1, 2], [0]),
        ]

        for face in invalid_faces:
            with self.subTest(face=face):
                mesh = self._create_mesh()
                mesh.faces = [face]

                with self.assertRaises(ValueError):
                    self._write_to_text(mesh)

    def test_invalid_coordinates(self):
        for value in [float("nan"), float("inf"), float("-inf")]:
            with self.subTest(value=value):
                mesh = self._create_mesh()
                mesh.vertices[0].x = value

                with self.assertRaises(ValueError):
                    self._write_to_text(mesh)

    def test_path_with_spaces_and_cyrillic(self):
        mesh = self._create_mesh()

        with TemporaryDirectory() as directory:
            path = Path(directory) / "Моя модель.obj"

            write_obj(mesh, str(path))

            self.assertTrue(path.is_file())
            self.assertEqual(read_obj(path), mesh)

    def test_invalid_mesh_does_not_overwrite_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "model.obj"

            path.write_text(
                "original content",
                encoding="utf-8"
            )

            mesh = self._create_mesh()
            mesh.faces[0].vertex_indices[0] = 100

            with self.assertRaises(ValueError):
                write_obj(mesh, path)

            self.assertEqual(
                path.read_text(encoding="utf-8"),
                "original content"
            )

    def test_missing_directory(self):
        mesh = self._create_mesh()

        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing" / "model.obj"

            with self.assertRaises(FileNotFoundError):
                write_obj(mesh, path)
