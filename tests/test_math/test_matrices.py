import unittest
from math3d.matrices import Matrix3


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


if __name__ == "__main__":
    unittest.main()