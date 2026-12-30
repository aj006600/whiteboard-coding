import copy
import unittest

from tests.support import load

m = load("ch06_03_matrix_multiply")
FUNCS = ["matrix_multiply"]


class TestMatrixMultiply(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]], [[58, 64], [139, 154]]),
            ([[1, 2], [3, 4]], [[5, 6], [7, 8]], [[19, 22], [43, 50]]),
            ([[1, 2], [3, 4]], [[1, 0], [0, 1]], [[1, 2], [3, 4]]),
            ([[2, -1], [0, 3]], [[-4], [5]], [[-13], [15]]),
        ]
        for name in FUNCS:
            for a, b, want in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(getattr(m, name)(a, b), want)

    def test_vectors(self):
        # 1 × n 乘 n × 1 是內積；n × 1 乘 1 × n 是 n × n
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([[1, 2, 3]], [[4], [5], [6]]), [[32]])
                self.assertEqual(getattr(m, name)([[1], [2]], [[3, 4]]), [[3, 4], [6, 8]])

    def test_order_matters(self):
        a = [[1, 2, 3], [4, 5, 6]]
        b = [[7, 8], [9, 10], [11, 12]]
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(b, a), [[39, 54, 69], [49, 68, 87], [59, 82, 105]])

    def test_dimension_mismatch(self):
        for name in FUNCS:
            for a, b in (([[1, 2, 3], [4, 5, 6]], [[1, 0], [0, 1]]), ([], [[1]]), ([[1]], [])):
                with self.subTest(func=name, a=a, b=b):
                    with self.assertRaises(ValueError):
                        getattr(m, name)(a, b)

    def test_inputs_unchanged(self):
        for name in FUNCS:
            with self.subTest(func=name):
                a, b = [[1, 2], [3, 4]], [[5, 6], [7, 8]]
                before = copy.deepcopy((a, b))
                getattr(m, name)(a, b)
                self.assertEqual((a, b), before)



class TestCosineSimilarity(unittest.TestCase):
    def test_cases(self):
        cases = [
            ([1, 2, 3], [2, 4, 6], 1.0),
            ([1, 0], [0, 1], 0.0),
            ([1, 0], [-1, 0], -1.0),
            ([1, 1], [1, 0], 0.7071067811865475),
            ([3, 4], [4, 3], 0.96),
        ]
        for a, b, want in cases:
            with self.subTest(a=a, b=b):
                self.assertAlmostEqual(m.cosine_similarity(a, b), want)


if __name__ == "__main__":
    unittest.main()
