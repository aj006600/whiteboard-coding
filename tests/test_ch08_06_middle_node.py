import unittest

from tests.support import linked, load

m = load("ch08_06_middle_node")
FUNCS = ["middle_node_count", "middle_node"]


def nth_node(head, k):
    for _ in range(k):
        head = head.next
    return head


class TestMiddleNode(unittest.TestCase):
    def test_returns_the_middle_node_itself(self):
        # 偶數個時要偏右：n 個節點時是第 n // 2 個（從 0 數）
        for name in FUNCS:
            for n in (1, 2, 3, 4, 5, 6):
                with self.subTest(func=name, n=n):
                    head = linked(m, list(range(1, n + 1)))
                    self.assertIs(getattr(m, name)(head), nth_node(head, n // 2))

    def test_values(self):
        for name in FUNCS:
            for values, want in (([1, 2, 3, 4, 5], 3), ([1, 2, 3, 4], 3), ([7], 7)):
                with self.subTest(func=name, values=values):
                    self.assertEqual(getattr(m, name)(linked(m, values)).val, want)

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None))


if __name__ == "__main__":
    unittest.main()
