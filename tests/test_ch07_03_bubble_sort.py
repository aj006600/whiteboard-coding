import unittest

from tests.support import load

m = load("ch07_03_bubble_sort")
FUNCS = ["bubble_sort_basic", "bubble_sort_early_exit"]
CASES = [
    [5, 1, 4, 2, 8],
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 3, 1, 3, 1],
    [0, -2, 7, -2, 5],
    [9, 8, 7, 1, 2, 3, 6, 5, 4, 0],
]


class TestBubbleSort(unittest.TestCase):
    def test_sorts(self):
        for name in FUNCS:
            for nums in CASES:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums[:]), sorted(nums))

    def test_in_place_and_returns_same_list(self):
        for name in FUNCS:
            nums = [3, 1, 2]
            result = getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertIs(result, nums)
                self.assertEqual(nums, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
