import unittest

from tests.support import load

m = load("ch06_05_merge_sorted")
FUNCS = ["merge_builtin", "merge_two_pointers"]


class TestMergeSorted(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([1, 3, 5], [2, 4, 6, 8], [1, 2, 3, 4, 5, 6, 8]),
            ([1, 2, 3], [4, 5], [1, 2, 3, 4, 5]),
            ([4, 5], [1, 2, 3], [1, 2, 3, 4, 5]),
            ([1, 2, 2], [2, 3], [1, 2, 2, 2, 3]),
            ([-5, 0], [-3, 7], [-5, -3, 0, 7]),
        ]
        for name in FUNCS:
            for a, b, want in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(getattr(m, name)(a, b), want)

    def test_empty(self):
        cases = [([], [1, 2], [1, 2]), ([1, 2], [], [1, 2]), ([], [], [])]
        for name in FUNCS:
            for a, b, want in cases:
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(getattr(m, name)(a, b), want)

    def test_does_not_modify_input(self):
        for name in FUNCS:
            a, b = [1, 3], [2]
            getattr(m, name)(a, b)
            with self.subTest(func=name):
                self.assertEqual((a, b), ([1, 3], [2]))


if __name__ == "__main__":
    unittest.main()
