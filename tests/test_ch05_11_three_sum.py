import unittest

from tests.support import load

m = load("ch05_11_three_sum")
FUNCS = ["three_sum_brute", "three_sum"]


class TestThreeSum(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
            ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]]),
            ([3, -1, -2], [[-2, -1, 3]]),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_duplicates(self):
        cases = [([0, 0, 0, 0], [[0, 0, 0]]), ([-2, 0, 0, 2, 2], [[-2, 0, 2]]), ([-1, -1, -1, 2, 2], [[-1, -1, 2]])]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_none_found(self):
        for name in FUNCS:
            for nums in ([0, 1, 1], [], [1], [1, 2], [1, 2, 3]):
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), [])

    def test_input_not_changed(self):
        for name in FUNCS:
            with self.subTest(func=name):
                nums = [2, -1, -1]
                getattr(m, name)(nums)
                self.assertEqual(nums, [2, -1, -1])


if __name__ == "__main__":
    unittest.main()
