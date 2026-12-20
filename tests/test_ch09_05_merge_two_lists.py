import unittest

from tests.support import linked, load, values_of

m = load("ch09_05_merge_two_lists")
FUNCS = ["merge_two_lists_copy", "merge_two_lists", "merge_two_lists_recursive"]


class TestMergeTwoLists(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([1, 3, 5], [2, 4, 6, 8]),
            ([1, 2, 2], [2, 3]),
            ([5], [1, 2, 3]),
            ([-3, 0], [-5, -1, 7]),
        ]
        for name in FUNCS:
            for a, b in cases:
                with self.subTest(func=name, a=a, b=b):
                    got = getattr(m, name)(linked(m, a), linked(m, b))
                    self.assertEqual(values_of(got), sorted(a + b))

    def test_one_side_empty(self):
        for name in FUNCS:
            for a, b in (([], [1, 2]), ([1, 2], [])):
                with self.subTest(func=name, a=a, b=b):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, a), linked(m, b))), [1, 2])

    def test_both_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None, None))


if __name__ == "__main__":
    unittest.main()
