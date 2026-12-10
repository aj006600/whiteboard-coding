import unittest

from tests.support import load

m = load("ch09_01_reverse_linked_list")
FUNCS = ["reverse_list_copy", "reverse_list_iterative", "reverse_list_recursive"]


def build(values):
    head = None
    for v in reversed(values):
        head = m.ListNode(v, head)
    return head


def to_list(head, limit=100):
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


class TestReverseLinkedList(unittest.TestCase):
    def test_normal(self):
        for name in FUNCS:
            for values in ([1, 2, 3], [1, 2, 3, 4, 5], [5, 5, 1]):
                with self.subTest(func=name, values=values):
                    self.assertEqual(to_list(getattr(m, name)(build(values))), values[::-1])

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None))

    def test_one_and_two_nodes(self):
        for name in FUNCS:
            for values in ([7], [1, 2]):
                with self.subTest(func=name, values=values):
                    self.assertEqual(to_list(getattr(m, name)(build(values))), values[::-1])

    def test_tail_points_to_none(self):
        # 反轉後最後一個節點的 next 必須是 None，不然會形成環
        for name in FUNCS:
            with self.subTest(func=name):
                head = getattr(m, name)(build([1, 2, 3]))
                self.assertEqual(len(to_list(head)), 3)


if __name__ == "__main__":
    unittest.main()
