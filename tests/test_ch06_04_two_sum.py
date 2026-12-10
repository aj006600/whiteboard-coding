import unittest

from tests.support import load

m = load("ch06_04_two_sum")
FUNCS = ["two_sum_brute", "two_sum_dict"]


class TestTwoSum(unittest.TestCase):
    def test_one_answer(self):
        cases = [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([3, 3], 6, [0, 1]),
            ([-1, -2, -3, -4, -5], -8, [2, 4]),
            ([0, 4, 3, 0], 0, [0, 3]),
        ]
        for name in FUNCS:
            for nums, target, want in cases:
                with self.subTest(func=name, nums=nums, target=target):
                    self.assertEqual(getattr(m, name)(nums, target), want)

    def test_no_answer(self):
        cases = [([1, 2], 7), ([], 0), ([5], 10), ([3, 4], 6)]
        for name in FUNCS:
            for nums, target in cases:
                with self.subTest(func=name, nums=nums, target=target):
                    self.assertIsNone(getattr(m, name)(nums, target))

    def test_any_valid_pair(self):
        # 有兩組答案：[0, 2] 和 [1, 2] 都對
        nums, target = [1, 1, 5], 6
        for name in FUNCS:
            with self.subTest(func=name):
                i, j = getattr(m, name)(nums, target)
                self.assertLess(i, j)
                self.assertEqual(nums[i] + nums[j], target)


if __name__ == "__main__":
    unittest.main()
