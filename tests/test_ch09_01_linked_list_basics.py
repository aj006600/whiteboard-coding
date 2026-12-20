import unittest

from tests.support import linked, load, values_of

m = load("ch09_01_linked_list_basics")
BUILD = ["build_list_no_dummy", "build_list"]
LENGTH = ["list_length", "list_length_recursive"]
CASES = ([1, 2, 3], [7], [5, 5, 1], [0, -1, 2, 0])


class TestBuildList(unittest.TestCase):
    def test_values_in_order(self):
        for name in BUILD:
            for values in CASES:
                with self.subTest(func=name, values=values):
                    self.assertEqual(values_of(getattr(m, name)(values)), values)

    def test_empty(self):
        for name in BUILD:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)([]))

    def test_last_node_points_to_none(self):
        for name in BUILD:
            with self.subTest(func=name):
                head = getattr(m, name)([1, 2, 3])
                self.assertIsNotNone(head)
                self.assertIsNone(head.next.next.next)


class TestToList(unittest.TestCase):
    def test_values(self):
        for values in CASES:
            with self.subTest(func="to_list", values=values):
                self.assertEqual(m.to_list(linked(m, values)), values)

    def test_empty(self):
        with self.subTest(func="to_list"):
            self.assertEqual(m.to_list(None), [])


class TestLength(unittest.TestCase):
    def test_lengths(self):
        for name in LENGTH:
            for values in CASES + (list(range(100)),):
                with self.subTest(func=name, n=len(values)):
                    self.assertEqual(getattr(m, name)(linked(m, values)), len(values))

    def test_empty(self):
        for name in LENGTH:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(None), 0)


if __name__ == "__main__":
    unittest.main()
