import unittest

from tests.support import load

m = load("ch06_08_most_frequent")
FUNCS = ["most_frequent_builtin", "most_frequent_brute", "most_frequent_dict"]


class TestMostFrequent(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([1, 3, 2, 3, 1, 3], 3),
            ([5], 5),
            (["a", "b", "b"], "b"),
            ([-1, -1, 2], -1),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_tie_returns_first_seen(self):
        cases = [
            ([2, 1, 1, 2], 2),
            ([1, 2, 2, 1], 1),
            ([4, 5, 6], 4),
        ]
        for name in FUNCS:
            for nums, want in cases:
                with self.subTest(func=name, nums=nums):
                    self.assertEqual(getattr(m, name)(nums), want)

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)([]))


if __name__ == "__main__":
    unittest.main()
