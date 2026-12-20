import copy
import unittest

from tests.support import load

m = load("ch10_03_spiral_order")
FUNCS = ["spiral_order_turn", "spiral_order"]


class TestSpiralOrder(unittest.TestCase):
    def test_square(self):
        cases = [
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
            ([[1, 2], [3, 4]], [1, 2, 4, 3]),
            ([[7]], [7]),
            (
                [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
                [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10],
            ),
        ]
        for name in FUNCS:
            for matrix, want in cases:
                with self.subTest(func=name, matrix=matrix):
                    self.assertEqual(getattr(m, name)(matrix), want)

    def test_not_square(self):
        cases = [
            ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]], [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]),
            ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),
        ]
        for name in FUNCS:
            for matrix, want in cases:
                with self.subTest(func=name, matrix=matrix):
                    self.assertEqual(getattr(m, name)(matrix), want)

    def test_single_row_and_column(self):
        # 只剩一列或一欄時最容易重複算
        for name in FUNCS:
            for matrix, want in (([[1, 2, 3]], [1, 2, 3]), ([[1], [2], [3]], [1, 2, 3])):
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


if __name__ == "__main__":
    unittest.main()
