import math
import unittest

from tests.support import load

m = load("ch02_08_unique_paths")
FUNCS = ["unique_paths_recursive", "unique_paths_memo", "unique_paths_table", "unique_paths_row"]
FAST = ["unique_paths_memo", "unique_paths_table", "unique_paths_row"]


class TestUniquePaths(unittest.TestCase):
    def test_examples(self):
        cases = [((3, 7), 28), ((3, 2), 3), ((3, 3), 6), ((7, 3), 28), ((1, 1), 1)]
        for name in FUNCS:
            for (rows, cols), want in cases:
                with self.subTest(func=name, m=rows, n=cols):
                    self.assertEqual(getattr(m, name)(rows, cols), want)

    def test_single_row_or_column(self):
        for name in FUNCS:
            for rows, cols in [(1, 5), (5, 1), (1, 10)]:
                with self.subTest(func=name, m=rows, n=cols):
                    self.assertEqual(getattr(m, name)(rows, cols), 1)

    def test_matches_combination(self):
        for name in FAST:
            for rows, cols in [(10, 10), (23, 12), (16, 16)]:
                with self.subTest(func=name, m=rows, n=cols):
                    self.assertEqual(getattr(m, name)(rows, cols), math.comb(rows + cols - 2, rows - 1))


if __name__ == "__main__":
    unittest.main()
