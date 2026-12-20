import unittest

from tests.support import load

m = load("ch07_04_selection_sort")
FUNCS = ["selection_sort_new_list", "selection_sort_in_place"]
CASES = [
    [64, 25, 12, 22, 11],
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4],
    [4, 3, 2, 1],
    [2, 1, 2, 1, 2],
    [0, -3, 8, -3, 5],
]


class TestSelectionSort(unittest.TestCase):
    def test_sorts(self):
        for name in FUNCS:
            for nums in CASES:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums[:]), sorted(nums))

    def test_new_list_keeps_input(self):
        nums = [3, 1, 2]
        result = m.selection_sort_new_list(nums)
        self.assertEqual(result, [1, 2, 3])
        self.assertEqual(nums, [3, 1, 2])
        self.assertIsNot(result, nums)

    def test_in_place_returns_same_list(self):
        nums = [3, 1, 2]
        result = m.selection_sort_in_place(nums)
        self.assertIs(result, nums)
        self.assertEqual(nums, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
