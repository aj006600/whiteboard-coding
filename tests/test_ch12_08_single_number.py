import unittest

from tests.support import load

m = load("ch12_08_single_number")
FUNCS = ["single_number_count", "single_number_set", "single_number_xor"]


class TestSingleNumber(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1, 3, 1], 3),
            ([7, 9, 9, 8, 7], 8),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_single_element(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)([1]), 1)

    def test_zero_and_negative(self):
        for name in FUNCS:
            for nums, want in (([0, 5, 5], 0), ([-3, 5, 5], -3), ([-1, -1, -2], -2)):
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)


if __name__ == "__main__":
    unittest.main()
