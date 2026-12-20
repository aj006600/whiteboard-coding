import unittest

from tests.support import linked, load, values_of

m = load("ch09_03_remove_duplicates")
FUNCS = ["remove_duplicates_seen", "remove_duplicates"]


class TestRemoveDuplicates(unittest.TestCase):
    def test_sorted(self):
        cases = [
            ([1, 1, 2], [1, 2]),
            ([1, 1, 2, 3, 3], [1, 2, 3]),
            ([1, 2, 3], [1, 2, 3]),
            ([-3, -3, 0, 0, 0, 5], [-3, 0, 5]),
        ]
        for name in FUNCS:
            for values, want in cases:
                with self.subTest(func=name, values=values):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values))), want)

    def test_three_in_a_row(self):
        for name in FUNCS:
            for values, want in (([2, 2, 2], [2]), ([1, 2, 2, 2, 3], [1, 2, 3])):
                with self.subTest(func=name, values=values):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values))), want)

    def test_one_and_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(values_of(getattr(m, name)(linked(m, [5]))), [5])
                self.assertIsNone(getattr(m, name)(None))

    def test_unsorted_with_set(self):
        # 只有用 set 的版本處理得了沒排序的 list
        with self.subTest(func="remove_duplicates_seen"):
            self.assertEqual(values_of(m.remove_duplicates_seen(linked(m, [3, 1, 3, 2, 1]))), [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
