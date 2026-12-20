import unittest

from tests.support import load

m = load("ch07_05_insertion_sort")
FUNCS = ["insertion_sort_swap", "insertion_sort_shift"]
CASES = [
    [5, 2, 4, 6, 1, 3],
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 3, 1, 3, 1],
    [0, -2, 7, -2, 5],
    [9, 8, 7, 1, 2, 3, 6, 5, 4, 0],
]


class TestInsertionSort(unittest.TestCase):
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
