import itertools
import unittest

from tests.support import load

m = load("ch02_11_longest_increasing_subsequence")
FUNCS = ["lis_dp", "lis_bisect"]


def brute_force(nums):
    for size in range(len(nums), 0, -1):
        for combo in itertools.combinations(nums, size):
            if all(a < b for a, b in zip(combo, combo[1:])):
                return size
    return 0


class TestLongestIncreasingSubsequence(unittest.TestCase):
    def test_examples(self):
        cases = [
            ([10, 9, 2, 5, 3, 7, 101, 18], 4),
            ([0, 1, 0, 3, 2, 3], 4),
            ([7, 7, 7, 7], 1),
            ([1, 3, 6, 7, 2], 4),
            ([5, 4, 3, 2, 1], 1),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_empty_and_one(self):
        for name in FUNCS:
            for nums, want in [([], 0), ([42], 1)]:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_matches_brute_force(self):
        samples = [[(i * 37 + 11) % 13 for i in range(k)] for k in range(2, 12)] + [[3, 4, 1], [2, 2, 3, 1, 4]]
        for name in FUNCS:
            for nums in samples:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), brute_force(nums))

    def test_does_not_modify_input(self):
        for name in FUNCS:
            nums = [10, 9, 2, 5, 3, 7, 101, 18]
            getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertEqual(nums, [10, 9, 2, 5, 3, 7, 101, 18])


if __name__ == "__main__":
    unittest.main()
