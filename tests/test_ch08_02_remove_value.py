import unittest

from tests.support import linked, load, values_of

m = load("ch08_02_remove_value")
FUNCS = ["remove_value_no_dummy", "remove_value"]


class TestRemoveValue(unittest.TestCase):
    def test_normal(self):
        cases = [
            ([1, 2, 6, 3, 6], 6, [1, 2, 3]),
            ([1, 2, 3], 4, [1, 2, 3]),
            ([1, 2, 6], 6, [1, 2]),
        ]
        for name in FUNCS:
            for values, val, want in cases:
                with self.subTest(func=name, values=values, val=val):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values), val)), want)

    def test_head_removed(self):
        for name in FUNCS:
            for values, val, want in (([6, 6, 1], 6, [1]), ([6, 1, 6], 6, [1])):
                with self.subTest(func=name, values=values, val=val):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values), val)), want)

    def test_consecutive(self):
        for name in FUNCS:
            for values, val, want in (([1, 6, 6, 2], 6, [1, 2]), ([1, 6, 6, 6], 6, [1])):
                with self.subTest(func=name, values=values, val=val):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values), val)), want)

    def test_everything_removed(self):
        for name in FUNCS:
            for values in ([7, 7], [7]):
                with self.subTest(func=name, values=values):
                    self.assertIsNone(getattr(m, name)(linked(m, values), 7))

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None, 1))


if __name__ == "__main__":
    unittest.main()
