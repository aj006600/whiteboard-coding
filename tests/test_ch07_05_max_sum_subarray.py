import unittest

from tests.support import load

m = load("ch07_05_max_sum_subarray")
FUNCS = ["max_sum_brute", "max_sum_window"]


class TestMaxSumSubarray(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([2, 1, 5, 1, 3, 2], 3, 9),
            ([1, -2, 3, -1, 2], 2, 2),
            ([1, 2, 9], 2, 11),
            ([5, 1, 1, 1], 2, 6),
            ([4], 1, 4),
            ([1, 2, 3], 3, 6),
        ]
        for name in FUNCS:
            for nums, k, want in cases:
                with self.subTest(func=name, nums=nums, k=k):
                    self.assertEqual(getattr(m, name)(nums, k), want)

    def test_all_negative(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([-3, -1, -2], 2), -3)

    def test_invalid_k(self):
        for name in FUNCS:
            for nums, k in (([1, 2], 3), ([], 1), ([1, 2], 0), ([1, 2], -1)):
                with self.subTest(func=name, nums=nums, k=k):
                    self.assertIsNone(getattr(m, name)(nums, k))

    def test_matches_brute_force(self):
        nums = [(i * 7) % 11 - 5 for i in range(40)]
        for name in FUNCS:
            for k in range(1, 41):
                want = max(sum(nums[s:s + k]) for s in range(len(nums) - k + 1))
                with self.subTest(func=name, k=k):
                    self.assertEqual(getattr(m, name)(nums, k), want)


if __name__ == "__main__":
    unittest.main()
