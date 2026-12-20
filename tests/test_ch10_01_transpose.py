import copy
import unittest

from tests.support import load

m = load("ch10_01_transpose")
FUNCS = ["transpose_zip", "transpose"]


class TestTranspose(unittest.TestCase):
    def test_shapes(self):
        cases = [
            ([[1, 2, 3], [4, 5, 6]], [[1, 4], [2, 5], [3, 6]]),
            ([[1, 4], [2, 5], [3, 6]], [[1, 2, 3], [4, 5, 6]]),
            ([[1, 2], [3, 4]], [[1, 3], [2, 4]]),
            ([[1, 2, 3]], [[1], [2], [3]]),
            ([[1], [2], [3]], [[1, 2, 3]]),
            ([[7]], [[7]]),
        ]
        for name in FUNCS:
            for matrix, want in cases:
                with self.subTest(func=name, matrix=matrix):
                    self.assertEqual(getattr(m, name)(matrix), want)

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([]), [])

    def test_input_unchanged(self):
        for name in FUNCS:
            with self.subTest(func=name):
                matrix = [[1, 2, 3], [4, 5, 6]]
                before = copy.deepcopy(matrix)
                getattr(m, name)(matrix)
                self.assertEqual(matrix, before)

    def test_rows_are_separate_lists(self):
        # [[0] * rows] * cols 會讓每一列是同一個 list
        for name in FUNCS:
            with self.subTest(func=name):
                result = getattr(m, name)([[1, 2, 3], [4, 5, 6]])
                self.assertIsNotNone(result)
                result[0][0] = 99
                self.assertEqual(result[1][0], 2)


if __name__ == "__main__":
    unittest.main()
