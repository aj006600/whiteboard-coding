import unittest

from tests.support import load

m = load("ch06_02_second_largest")
FUNCS = ["second_largest_sort", "second_largest_one_pass"]


class TestSecondLargest(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 7, 1, 9, 4], 7),
            ([9, 7], 7),
            ([7, 9], 7),
            ([1, 2, 3, 4, 5], 4),
            ([5, 4, 3, 2, 1], 4),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_duplicates(self):
        cases = [
            ([5, 5, 3], 3),
            ([3, 5, 5], 3),
            ([9, 9, 7, 7, 1], 7),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_negative_numbers(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([-3, -8, -1]), -3)

    def test_no_second_value(self):
        for name in FUNCS:
            for nums in ([], [4], [5, 5], [0, 0, 0]):
                with self.subTest(func=name, nums=nums):
                    self.assertIsNone(getattr(m, name)(nums))


if __name__ == "__main__":
    unittest.main()
