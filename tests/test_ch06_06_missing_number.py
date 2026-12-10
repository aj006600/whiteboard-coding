import unittest

from tests.support import load

m = load("ch06_06_missing_number")
FUNCS = ["missing_set", "missing_sum"]


class TestMissingNumber(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 1, 5, 2], 4),
            ([2, 3], 1),
            ([1, 2], 3),
            ([7, 2, 6, 1, 3, 4], 5),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_edges(self):
        # 空的代表 n = 1、少的是 1；只有一個數字代表 n = 2
        cases = [([], 1), ([1], 2), ([2], 1)]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_large(self):
        nums = list(range(1, 10001))
        nums.remove(4321)
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(nums), 4321)


if __name__ == "__main__":
    unittest.main()
