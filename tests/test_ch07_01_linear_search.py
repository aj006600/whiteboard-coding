import unittest

from tests.support import load

m = load("ch07_01_linear_search")
FUNCS = ["linear_search_builtin", "linear_search_loop"]


class TestLinearSearch(unittest.TestCase):
    def check(self, cases):
        for name in FUNCS:
            for nums, target, want in cases:
                with self.subTest(func=name, nums=nums, target=target):
                    self.assertEqual(getattr(m, name)(nums, target), want)

    def test_found(self):
        self.check([
            ([4, 2, 7, 2], 7, 2),
            ([4, 2, 7, 2], 4, 0),
            ([4, 2, 7, 9], 9, 3),
            (["a", "b", "c"], "b", 1),
        ])

    def test_first_of_duplicates(self):
        self.check([([4, 2, 7, 2], 2, 1), ([5, 5, 5], 5, 0)])

    def test_not_found(self):
        self.check([([4, 2, 7, 2], 5, -1), ([1], 2, -1)])

    def test_empty_and_single(self):
        self.check([([], 1, -1), ([3], 3, 0)])


if __name__ == "__main__":
    unittest.main()
