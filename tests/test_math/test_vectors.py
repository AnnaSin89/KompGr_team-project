import unittest
from math3d.vectors import Vector2, Vector3, Vector4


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


    def test_length(self):
        a = Vector2(4, 3)
        self.assertAlmostEqual(a.length(), 5)

    def test_length_zero(self):
        a = Vector2(0, 0)
        self.assertEqual(a.length(), 0)

    def test_normalized(self):
        a = Vector2(4, 3)
        result = a.normalized()
        self.assertAlmostEqual(result.x, 0.8)
        self.assertAlmostEqual(result.y, 0.6)
        self.assertAlmostEqual(result.length(), 1)
        self.assertEqual(a, Vector2(4, 3))

    def test_normalized_zero(self):
        a = Vector2(0, 0)
        with self.assertRaises(ValueError):
            a.normalized()

    def test_dot(self):
        a = Vector2(3, 2)
        b = Vector2(1, 3)
        self.assertEqual(a.dot(b), 9)

    def test_dot_perpendicular(self):
        a = Vector2(1, 0)
        b = Vector2(0, 1)
        self.assertEqual(a.dot(b), 0)



class TestVector3(unittest.TestCase):

    def test_add(self):
        a = Vector3(1, 2, 3)
        b = Vector3(4, 5, 6)
        self.assertEqual(a + b, Vector3(5, 7, 9))

    def test_sub(self):
        a = Vector3(1, 2, 3)
        b = Vector3(4, 5, 6)
        self.assertEqual(a - b, Vector3(-3, -3, -3))

    def test_mul(self):
        a = Vector3(1, 2, 3)
        self.assertEqual(a * 2, Vector3(2, 4, 6))
        self.assertEqual(a * -2, Vector3(-2, -4, -6))

    def test_div(self):
        a = Vector3(2, 4, 6)
        self.assertEqual(a / 2, Vector3(1, 2, 3))

    def test_div_zero(self):
        a = Vector3(1, 2, 3)
        with self.assertRaises(ZeroDivisionError):
            a / 0

    def test_length(self):
        a = Vector3(1, 2, 2)
        self.assertAlmostEqual(a.length(), 3)

    def test_normalized(self):
        a = Vector3(1, 2, 2)
        result = a.normalized()
        self.assertAlmostEqual(result.x, 1 / 3)
        self.assertAlmostEqual(result.y, 2 / 3)
        self.assertAlmostEqual(result.z, 2 / 3)
        self.assertAlmostEqual(result.length(), 1)

    def test_normalized_zero(self):
        a = Vector3(0, 0, 0)
        with self.assertRaises(ValueError):
            a.normalized()

    def test_dot(self):
        a = Vector3(1, 2, 3)
        b = Vector3(4, 5, 6)
        self.assertEqual(a.dot(b), 32)

    def test_cross(self):
        a = Vector3(1, 0, 0)
        b = Vector3(0, 1, 0)
        self.assertEqual(a.cross(b), Vector3(0, 0, 1))
        self.assertEqual(b.cross(a), Vector3(0, 0, -1))

    def test_cross_parallel(self):
        a = Vector3(1, 2, 3)
        self.assertEqual(a.cross(a), Vector3(0, 0, 0))

    def test_zero_vector_operations(self):
        a = Vector3(1, 2, 3)
        zero = Vector3(0, 0, 0)
        self.assertEqual(a + zero, a)
        self.assertEqual(a - a, zero)
        self.assertEqual(a * 0, zero)
        self.assertEqual(zero.length(), 0)
        self.assertEqual(a.dot(zero), 0)

    def test_operations_do_not_change_vectors(self):
        a = Vector3(1, 2, 3)
        b = Vector3(4, 5, 6)

        a + b
        a - b
        a * 2
        a / 2
        a.normalized()
        a.dot(b)
        a.cross(b)

        self.assertEqual(a, Vector3(1, 2, 3))
        self.assertEqual(b, Vector3(4, 5, 6))



class TestVector4(unittest.TestCase):

    def test_add(self):
        a = Vector4(1, 2, 3, 4)
        b = Vector4(5, 6, 7, 8)
        self.assertEqual(a + b, Vector4(6, 8, 10, 12))

    def test_sub(self):
        a = Vector4(1, 2, 3, 4)
        b = Vector4(5, 6, 7, 8)
        self.assertEqual(a - b, Vector4(-4, -4, -4, -4))

    def test_mul(self):
        a = Vector4(1, 2, 3, 4)
        self.assertEqual(a * 2, Vector4(2, 4, 6, 8))
        self.assertEqual(a * -2, Vector4(-2, -4, -6, -8))

    def test_div(self):
        a = Vector4(2, 4, 6, 8)
        self.assertEqual(a / 2, Vector4(1, 2, 3, 4))

    def test_div_zero(self):
        a = Vector4(1, 2, 3, 4)
        with self.assertRaises(ZeroDivisionError):
            a / 0

    def test_length(self):
        a = Vector4(1, 2, 2, 4)
        self.assertAlmostEqual(a.length(), 5)

    def test_normalized(self):
        a = Vector4(1, 2, 2, 4)
        result = a.normalized()
        self.assertAlmostEqual(result.x, 0.2)
        self.assertAlmostEqual(result.y, 0.4)
        self.assertAlmostEqual(result.z, 0.4)
        self.assertAlmostEqual(result.w, 0.8)
        self.assertAlmostEqual(result.length(), 1)

    def test_normalized_zero(self):
        a = Vector4(0, 0, 0, 0)
        with self.assertRaises(ValueError):
            a.normalized()

    def test_dot(self):
        a = Vector4(1, 2, 3, 4)
        b = Vector4(5, 6, 7, 8)
        self.assertEqual(a.dot(b), 70)

    def test_zero_vector_operations(self):
        a = Vector4(1, 2, 3, 4)
        zero = Vector4(0, 0, 0, 0)
        self.assertEqual(a + zero, a)
        self.assertEqual(a - a, zero)
        self.assertEqual(a * 0, zero)
        self.assertEqual(zero.length(), 0)
        self.assertEqual(a.dot(zero), 0)

    def test_operations_do_not_change_vectors(self):
        a = Vector4(1, 2, 3, 4)
        b = Vector4(5, 6, 7, 8)

        a + b
        a - b
        a * 2
        a / 2
        a.normalized()
        a.dot(b)

        self.assertEqual(a, Vector4(1, 2, 3, 4))
        self.assertEqual(b, Vector4(5, 6, 7, 8))

if __name__ == "__main__":
    unittest.main()
