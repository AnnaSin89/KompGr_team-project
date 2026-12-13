
import unittest

from math3d.vectors import Vector2


class TestVector2(unittest.TestCase):

    def test_add(self):
        a = Vector2(3, 2)
        b = Vector2(1, 3)
        self.assertEqual(a + b, Vector2(4, 5))

    def test_sub(self):
        a = Vector2(3, 2)
        b = Vector2(1, 3)
        self.assertEqual(a - b, Vector2(2, -1))

    def test_add_zero(self):
        a = Vector2(3, 2)
        self.assertEqual(a + Vector2(0, 0), a)

    def test_sub_self(self):
        a = Vector2(3, 2)
        self.assertEqual(a - a, Vector2(0, 0))

    def test_operations_do_not_change_vectors(self):
        a = Vector2(3, 2)
        b = Vector2(1, 3)

        a + b
        a - b

        self.assertEqual(a, Vector2(3, 2))
        self.assertEqual(b, Vector2(1, 3))

    def test_mul(self):
        a = Vector2(3, 2)
        self.assertEqual(a * 2, Vector2(6, 4))

    def test_mul_zero(self):
        a = Vector2(3, 2)
        self.assertEqual(a * 0, Vector2(0, 0))

    def test_mul_negative(self):
        a = Vector2(3, 2)
        self.assertEqual(a * -2, Vector2(-6, -4))

    def test_div(self):
        a = Vector2(3, 2)
        self.assertEqual(a / 2, Vector2(1.5, 1))

    def test_div_zero(self):
        a = Vector2(3, 2)
        with self.assertRaises(ZeroDivisionError):
            a / 0

    def test_mul_div_do_not_change_vector(self):
        a = Vector2(3, 2)
        a * 2
        a / 2
        self.assertEqual(a, Vector2(3, 2))

if __name__ == "__main__":
    unittest.main()
