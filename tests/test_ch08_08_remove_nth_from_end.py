import unittest

from tests.support import linked, load, values_of

m = load("ch08_08_remove_nth_from_end")
FUNCS = ["remove_nth_from_end_count", "remove_nth_from_end"]


class TestRemoveNthFromEnd(unittest.TestCase):
    def test_middle_and_last(self):
        cases = [
            ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
            ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
            ([1, 2, 3, 4, 5], 3, [1, 2, 4, 5]),
            ([1, 2], 1, [1]),
        ]
        for name in FUNCS:
            for values, n, want in cases:
                with self.subTest(func=name, values=values, n=n):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values), n)), want)

    def test_remove_head(self):
        for name in FUNCS:
            for values, n, want in (([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]), ([1, 2], 2, [2])):
                with self.subTest(func=name, values=values, n=n):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values), n)), want)

    def test_only_node(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(linked(m, [1]), 1))


if __name__ == "__main__":
    unittest.main()
