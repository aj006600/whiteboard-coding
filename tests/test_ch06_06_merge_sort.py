import unittest

from tests.support import load

m = load("ch06_06_merge_sort")
FUNCS = ["merge_sort", "quick_sort"]
CASES = [
    [38, 27, 43, 3, 9, 82, 10],
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 3, 1, 3, 1],
    [0, -2, 7, -2, 5],
    [7, 7, 7, 7],
    [(i * 37) % 101 for i in range(300)],
    list(range(2000)),
]


class TestMerge(unittest.TestCase):
    def test_merge(self):
        cases = [
            ([1, 3, 5], [2, 4, 6, 8]),
            ([1, 2, 2], [2, 3]),
            ([], [1, 2]),
            ([1, 2], []),
            ([], []),
        ]
        for a, b in cases:
            with self.subTest(func="merge", a=a, b=b):
                self.assertEqual(m.merge(a, b), sorted(a + b))


class TestSort(unittest.TestCase):
    def test_sorts(self):
        for name in FUNCS:
            for nums in CASES:
                with self.subTest(func=name, n=len(nums), head=nums[:5]):
                    self.assertEqual(getattr(m, name)(nums[:]), sorted(nums))

    def test_returns_new_list_and_keeps_input(self):
        for name in FUNCS:
            for nums in ([3, 1, 2], [5]):
                original = nums[:]
                with self.subTest(func=name, nums=original):
                    result = getattr(m, name)(nums)
                    self.assertIsNot(result, nums)
                    self.assertEqual(nums, original)


if __name__ == "__main__":
    unittest.main()
