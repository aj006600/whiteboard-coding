import unittest

from tests.support import load

m = load("ch06_10_max_subarray")
FUNCS = ["max_subarray_brute", "max_subarray_kadane"]


class TestMaxSubarray(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
            ([5, 4, -1, 7, 8], 23),
            ([1, 2, 3], 6),
            ([2, -1, 2], 3),
            ([3, -10, 4], 4),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_edges(self):
        cases = [
            ([-3, -1, -2], -1),
            ([-5], -5),
            ([0], 0),
            ([7], 7),
            ([0, -1, 0], 0),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)


if __name__ == "__main__":
    unittest.main()
