import copy
import unittest

from tests.support import load

m = load("ch12_07_num_islands")
FUNCS = ["num_islands_dfs", "num_islands_bfs"]

LEETCODE_1 = [
    [1, 1, 1, 1, 0],
    [1, 1, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0],
]
LEETCODE_2 = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 1, 1],
]


class TestNumIslands(unittest.TestCase):
    def test_leetcode_examples(self):
        for name in FUNCS:
            for grid, want in ((LEETCODE_1, 1), (LEETCODE_2, 3)):
                with self.subTest(func=name, want=want):
                    self.assertEqual(getattr(m, name)(copy.deepcopy(grid)), want)

    def test_shapes(self):
        cases = [
            ([[1, 0, 1], [1, 1, 1]], 1),       # U 形：要往上走才連得起來
            ([[1, 0], [0, 1]], 2),             # 斜對角不算相連
            ([[0, 0], [0, 0]], 0),
            ([[1]], 1),
            ([[1, 0, 1, 0, 1]], 3),
            ([[1], [0], [1]], 2),
        ]
        for name in FUNCS:
            for grid, want in cases:
                with self.subTest(func=name, grid=grid):
                    self.assertEqual(getattr(m, name)(grid), want)

    def test_empty(self):
        for name in FUNCS:
            for grid in ([], [[]]):
                with self.subTest(func=name, grid=grid):
                    self.assertEqual(getattr(m, name)(grid), 0)

    def test_grid_not_changed(self):
        for name in FUNCS:
            with self.subTest(func=name):
                grid = copy.deepcopy(LEETCODE_2)
                getattr(m, name)(grid)
                self.assertEqual(grid, LEETCODE_2)


if __name__ == "__main__":
    unittest.main()
