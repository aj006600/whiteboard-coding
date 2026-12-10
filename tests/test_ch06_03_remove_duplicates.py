import unittest

from tests.support import load

m = load("ch06_03_remove_duplicates")
FUNCS = ["dedupe_builtin", "dedupe_loop", "dedupe_set"]


class TestRemoveDuplicates(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([3, 1, 3, 2, 1], [3, 1, 2]),
            ([1, 2, 3], [1, 2, 3]),
            (["b", "a", "b", "c", "a"], ["b", "a", "c"]),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_edges(self):
        cases = [
            ([], []),
            ([7], [7]),
            ([2, 2, 2, 2], [2]),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            nums = [3, 1, 3]
            getattr(m, name)(nums)
            with self.subTest(func=name):
                self.assertEqual(nums, [3, 1, 3])


if __name__ == "__main__":
    unittest.main()
