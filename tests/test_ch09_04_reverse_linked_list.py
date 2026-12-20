import unittest

from tests.support import linked, load, values_of

m = load("ch09_04_reverse_linked_list")
FUNCS = ["reverse_list_copy", "reverse_list_iterative", "reverse_list_recursive"]


class TestReverseLinkedList(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for values in ([1, 2, 3], [1, 2, 3, 4, 5], [5, 5, 1]):
                with self.subTest(func=name, values=values):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values))), values[::-1])

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None))

    def test_one_and_two_nodes(self):
        for name in FUNCS:
            for values in ([7], [1, 2]):
                with self.subTest(func=name, values=values):
                    self.assertEqual(values_of(getattr(m, name)(linked(m, values))), values[::-1])

    def test_tail_points_to_none(self):
        # 反轉後最後一個節點的 next 必須是 None，不然會形成環
        for name in FUNCS:
            with self.subTest(func=name):
                head = getattr(m, name)(linked(m, [1, 2, 3]))
                self.assertEqual(len(values_of(head)), 3)


if __name__ == "__main__":
    unittest.main()
