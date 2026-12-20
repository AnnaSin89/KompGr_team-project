
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from model_io.obj_reader import read_obj


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"


class ObjReaderTest(unittest.TestCase):

    def _read_from_text(self, text: str):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "model.obj"
            path.write_text(text, encoding="utf-8")
            return read_obj(path)

    def test_read_triangle(self):
        mesh = read_obj(FIXTURES / "triangle.obj")

        self.assertEqual(len(mesh.vertices), 3)
        self.assertEqual(len(mesh.texture_vertices), 0)
        self.assertEqual(len(mesh.normals), 0)
        self.assertEqual(len(mesh.faces), 1)

        vertex = mesh.vertices[0]
        self.assertEqual((vertex.x, vertex.y, vertex.z), (-1, -1, 0))

        face = mesh.faces[0]
        self.assertEqual(face.vertex_indices, [0, 1, 2])
        self.assertEqual(face.texture_indices, [None, None, None])
        self.assertEqual(face.normal_indices, [None, None, None])

    def test_read_textured_cube(self):
        mesh = read_obj(FIXTURES / "textured_cube.obj")

        self.assertEqual(len(mesh.vertices), 8)
        self.assertEqual(len(mesh.texture_vertices), 4)
        self.assertEqual(len(mesh.normals), 0)
        self.assertEqual(len(mesh.faces), 6)

        face = mesh.faces[0]
        self.assertEqual(face.vertex_indices, [0, 3, 2, 1])
        self.assertEqual(face.texture_indices, [0, 1, 2, 3])
        self.assertEqual(face.normal_indices, [None] * 4)

        for face in mesh.faces:
            self.assertEqual(len(face.vertex_indices), 4)

    def test_face_formats(self):
        mesh = self._read_from_text(
            "v 0 0 0\n"
            "v 1 0 0\n"
            "v 0 1 0\n"
            "vt 0 0\n"
            "vt 1 0\n"
            "vt 0 1\n"
            "vn 0 0 1\n"
            "f 1 2 3\n"
            "f 1/1 2/2 3/3\n"
            "f 1//1 2//1 3//1\n"
            "f 1/1/1 2/2/1 3/3/1\n"
        )

        self.assertEqual(len(mesh.faces), 4)

        for face in mesh.faces:
            self.assertEqual(face.vertex_indices, [0, 1, 2])

        self.assertEqual(mesh.faces[0].texture_indices, [None] * 3)
        self.assertEqual(mesh.faces[0].normal_indices, [None] * 3)

        self.assertEqual(mesh.faces[1].texture_indices, [0, 1, 2])
        self.assertEqual(mesh.faces[1].normal_indices, [None] * 3)

        self.assertEqual(mesh.faces[2].texture_indices, [None] * 3)
        self.assertEqual(mesh.faces[2].normal_indices, [0, 0, 0])

        self.assertEqual(mesh.faces[3].texture_indices, [0, 1, 2])
        self.assertEqual(mesh.faces[3].normal_indices, [0, 0, 0])

        self.assertEqual(len(mesh.normals), 1)

        normal = mesh.normals[0]
        self.assertEqual((normal.x, normal.y, normal.z), (0, 0, 1))

        uv = mesh.texture_vertices[1]
        self.assertEqual((uv.x, uv.y), (1, 0))

    def test_negative_indices(self):
        mesh = self._read_from_text(
            "v 0 0 0\n"
            "v 1 0 0\n"
            "v 0 1 0\n"
            "vt 0 0\n"
            "vt 1 0\n"
            "vt 0 1\n"
            "vn 0 0 1\n"
            "f -3/-3/-1 -2/-2/-1 -1/-1/-1\n"
            "v 0 0 2\n"
        )

        face = mesh.faces[0]

        self.assertEqual(len(mesh.vertices), 4)
        self.assertEqual(face.vertex_indices, [0, 1, 2])
        self.assertEqual(face.texture_indices, [0, 1, 2])
        self.assertEqual(face.normal_indices, [0, 0, 0])

    def test_invalid_indices(self):
        geometry = (
            "v 0 0 0\n"
            "v 1 0 0\n"
            "v 0 1 0\n"
            "vt 0 0\n"
            "vn 0 0 1\n"
        )

        invalid_faces = [
            "f 0 2 3",
            "f 1 2 4",
            "f -4 2 3",
            "f 1/0 2/1 3/1",
            "f 1/2 2/1 3/1",
            "f 1/-2 2/1 3/1",
            "f 1//0 2//1 3//1",
            "f 1//2 2//1 3//1",
            "f 1//-2 2//1 3//1",
        ]

        for face in invalid_faces:
            with self.subTest(face=face):
                with self.assertRaisesRegex(
                    ValueError, "строке 6"
                ):
                    self._read_from_text(geometry + face + "\n")


    def test_invalid_coordinates(self):
        invalid_lines = [
            "v 0 0",
            "v abc 0 0",
            "v nan 0 0",
            "v inf 0 0",
            "vt 0",
            "vt abc 0",
            "vn 0 0",
            "vn 0 inf 1",
        ]

        for line in invalid_lines:
            with self.subTest(line=line):
                with self.assertRaisesRegex(ValueError, "строке 1"):
                    self._read_from_text(line + "\n")

    def test_invalid_faces(self):
        vertices = (
            "v 0 0 0\n"
            "v 1 0 0\n"
            "v 0 1 0\n"
        )

        invalid_faces = [
            "f",
            "f 1",
            "f 1 2",
            "f /1 2 3",
            "f 1/ 2 3",
            "f 1// 2 3",
            "f 1/1/1/1 2 3",
            "f abc 2 3",
        ]

        for face in invalid_faces:
            with self.subTest(face=face):
                with self.assertRaisesRegex(ValueError, "строке 4"):
                    self._read_from_text(vertices + face + "\n")

    def test_empty_file(self):
        with self.assertRaisesRegex(ValueError, "не содержит вершин"):
            self._read_from_text("")

    def test_missing_faces(self):
        with self.assertRaisesRegex(ValueError, "не содержит полигонов"):
            self._read_from_text(
                "v 0 0 0\n"
                "v 1 0 0\n"
                "v 0 1 0\n"
            )

    def test_comments_and_blank_lines(self):
        mesh = self._read_from_text(
            "\ufeff# Тестовая модель\n"
            "\n"
            "  v 0 0 0  # Первая вершина\n"
            "v\t1\t0\t0\n"
            "v 0 1 0\n"
            "\n"
            "f 1 2 3 # Полигон\n"
        )

        self.assertEqual(len(mesh.vertices), 3)
        self.assertEqual(len(mesh.faces), 1)
        self.assertEqual(mesh.faces[0].vertex_indices, [0, 1, 2])

    def test_path_with_spaces_and_cyrillic(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "Моя модель.obj"

            path.write_text(
                "v 0 0 0\n"
                "v 1 0 0\n"
                "v 0 1 0\n"
                "f 1 2 3\n",
                encoding="utf-8"
            )

            mesh = read_obj(path)

            self.assertEqual(len(mesh.vertices), 3)
            self.assertEqual(len(mesh.faces), 1)

    def test_missing_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "missing.obj"

            with self.assertRaises(FileNotFoundError):
                read_obj(path)

