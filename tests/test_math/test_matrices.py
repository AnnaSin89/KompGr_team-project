import unittest
from math3d.matrices import Matrix3, Matrix4
from math3d.vectors import Vector3, Vector4

class TestMatrix3(unittest.TestCase):

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Matrix3([[1, 2], [3, 4]])

    def test_invalid_row(self):
        with self.assertRaises(ValueError):
            Matrix3([[1, 2, 3], [4, 5], [7, 8, 9]])

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Matrix3([[1, 2, 3], [4, "a", 6], [7, 8, 9]])

    def test_zero(self):
        self.assertEqual(Matrix3.zero().data, [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ])

    def test_identity(self):
        self.assertEqual(Matrix3.identity().data, [
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])

    def test_add(self):
        a = Matrix3.identity()
        b = Matrix3.identity()

        self.assertEqual((a + b).data, [
            [2, 0, 0],
            [0, 2, 0],
            [0, 0, 2]
        ])

    def test_sub(self):
        a = Matrix3.identity()
        self.assertEqual(a - a, Matrix3.zero())

    def test_operations_do_not_change_matrices(self):
        a = Matrix3.identity()
        b = Matrix3.identity()

        a + b
        a - b

        self.assertEqual(a, Matrix3.identity())
        self.assertEqual(b, Matrix3.identity())


    def test_matmul_matrix(self):
        a = Matrix3([
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ])

        b = Matrix3([
            [2, 1, 0],
            [3, 0, 1],
            [4, 1, 2]
        ])

        self.assertEqual((a @ b).data, [
            [20, 4, 8],
            [47, 10, 17],
            [74, 16, 26]
        ])

    def test_matmul_vector(self):
        a = Matrix3([
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ])

        self.assertEqual(
            a @ Vector3(1, 2, 3),
            Vector3(14, 32, 50)
        )

    def test_matmul_identity(self):
        a = Matrix3([
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ])

        self.assertEqual(a @ Matrix3.identity(), a)
        self.assertEqual(Matrix3.identity() @ a, a)

    def test_transpose(self):
        a = Matrix3([
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ])

        self.assertEqual(a.transpose().data, [
            [1, 4, 7],
            [2, 5, 8],
            [3, 6, 9]
        ])

    def test_inverse(self):
        a = Matrix3([
            [1, 2, 3],
            [0, 1, 4],
            [5, 6, 0]
        ])

        result = a @ a.inverse()
        expected = Matrix3.identity()

        for i in range(3):
            for j in range(3):
                self.assertAlmostEqual(
                    result.data[i][j],
                    expected.data[i][j]
                )

    def test_inverse_swap(self):
        a = Matrix3([
            [0, 2, 0],
            [1, 0, 0],
            [0, 0, 4]
        ])

        self.assertEqual(a @ a.inverse(), Matrix3.identity())

    def test_inverse_singular(self):
        with self.assertRaises(ValueError):
            Matrix3.zero().inverse()

    def test_new_operations_do_not_change_matrix(self):
        a = Matrix3([
            [2, 0, 0],
            [0, 3, 0],
            [0, 0, 4]
        ])

        a @ a
        a.transpose()
        a.inverse()

        self.assertEqual(a.data, [
            [2, 0, 0],
            [0, 3, 0],
            [0, 0, 4]
        ])

class TestMatrix4(unittest.TestCase):

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            Matrix4([[1, 2], [3, 4]])

    def test_invalid_row(self):
        with self.assertRaises(ValueError):
            Matrix4([
                [1, 2, 3, 4],
                [1, 2, 3],
                [1, 2, 3, 4],
                [1, 2, 3, 4]
            ])

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            Matrix4([
                [1, 2, 3, 4],
                [1, "a", 3, 4],
                [1, 2, 3, 4],
                [1, 2, 3, 4]
            ])

    def test_zero_identity(self):
        self.assertEqual(Matrix4.zero().data, [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ])

        self.assertEqual(Matrix4.identity().data, [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])

    def test_add_sub(self):
        a = Matrix4.identity()

        self.assertEqual((a + a).data, [
            [2, 0, 0, 0],
            [0, 2, 0, 0],
            [0, 0, 2, 0],
            [0, 0, 0, 2]
        ])

        self.assertEqual(a - a, Matrix4.zero())

    def test_matmul_matrix(self):
        a = Matrix4([
            [2, 0, 0, 0],
            [0, 3, 0, 0],
            [0, 0, 4, 0],
            [0, 0, 0, 1]
        ])

        b = Matrix4([
            [1, 0, 0, 1],
            [0, 1, 0, 2],
            [0, 0, 1, 3],
            [0, 0, 0, 1]
        ])

        self.assertEqual((a @ b).data, [
            [2, 0, 0, 2],
            [0, 3, 0, 6],
            [0, 0, 4, 12],
            [0, 0, 0, 1]
        ])

        self.assertEqual(a @ Matrix4.identity(), a)
        self.assertEqual(Matrix4.identity() @ a, a)

    def test_matmul_vector(self):
        a = Matrix4([
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ])

        self.assertEqual(
            a @ Vector4(1, 2, 3, 4),
            Vector4(30, 70, 110, 150)
        )

    def test_transpose(self):
        a = Matrix4([
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ])

        self.assertEqual(a.transpose().data, [
            [1, 5, 9, 13],
            [2, 6, 10, 14],
            [3, 7, 11, 15],
            [4, 8, 12, 16]
        ])

    def test_inverse(self):
        a = Matrix4([
            [2, 1, 0, 3],
            [0, 3, 1, 2],
            [0, 0, 4, 1],
            [0, 0, 0, 1]
        ])

        result = a @ a.inverse()
        expected = Matrix4.identity()

        for i in range(4):
            for j in range(4):
                self.assertAlmostEqual(
                    result.data[i][j],
                    expected.data[i][j]
                )

    def test_inverse_swap(self):
        a = Matrix4([
            [0, 1, 0, 0],
            [1, 0, 0, 0],
            [0, 0, 2, 0],
            [0, 0, 0, 4]
        ])

        self.assertEqual(a @ a.inverse(), Matrix4.identity())

    def test_inverse_singular(self):
        with self.assertRaises(ValueError):
            Matrix4.zero().inverse()

        with self.assertRaises(ValueError):
            Matrix4([
                [1, 2, 3, 4],
                [1, 2, 3, 4],
                [0, 0, 1, 0],
                [0, 0, 0, 1]
            ]).inverse()

    def test_operations_do_not_change_matrix(self):
        a = Matrix4([
            [2, 0, 0, 1],
            [0, 3, 0, 2],
            [0, 0, 4, 3],
            [0, 0, 0, 1]
        ])

        original = [row.copy() for row in a.data]

        a + a
        a - a
        a @ a
        a.transpose()
        a.inverse()

        self.assertEqual(a.data, original)



if __name__ == "__main__":
    unittest.main()