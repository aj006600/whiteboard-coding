import unittest

from tests.support import load

m = load("ch06_01_max_min")
FUNCS = ["max_min_builtin", "max_min_loop"]


class TestMaxMin(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 7, 1, 9, 4], (9, 1)),
            ([9, 1], (9, 1)),
            ([1, 9], (9, 1)),
            ([4, 4, 2, 8, 8], (8, 2)),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_edges(self):
        cases = [
            ([-5], (-5, -5)),
            ([-3, -8, -1], (-1, -8)),
            ([0, 0, 0], (0, 0)),
            ([], None),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            nums = [3, 7, 1]
            getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertEqual(nums, [3, 7, 1])


if __name__ == "__main__":
    unittest.main()
