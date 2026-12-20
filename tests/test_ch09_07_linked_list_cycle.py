import unittest

from tests.support import linked, load

m = load("ch09_07_linked_list_cycle")
FUNCS = ["has_cycle_seen", "has_cycle"]


def with_cycle(values, pos):
    """Build the list; if pos >= 0, the last node's next goes back to the node at index pos."""
    head = linked(m, values)
    if pos >= 0:
        tail = target = head
        while tail.next:
            tail = tail.next
        for _ in range(pos):
            target = target.next
        tail.next = target
    return head


class TestHasCycle(unittest.TestCase):
    def test_cycle(self):
        cases = [([3, 2, 0, -4], 1), ([1, 2], 0), ([1], 0), ([1, 2, 3, 4, 5, 6], 5), ([1, 2, 3, 4, 5], 0)]
        for name in FUNCS:
            for values, pos in cases:
                with self.subTest(func=name, values=values, pos=pos):
                    self.assertIs(getattr(m, name)(with_cycle(values, pos)), True)

    def test_no_cycle(self):
        for name in FUNCS:
            for values in ([1], [1, 2], [1, 2, 3], [1, 2, 3, 4, 5]):
                with self.subTest(func=name, values=values):
                    self.assertIs(getattr(m, name)(with_cycle(values, -1)), False)

    def test_repeated_values_without_cycle(self):
        # 值重複不等於有環：比的是節點本身
        for name in FUNCS:
            for values in ([1, 2, 1], [5, 5, 5, 5]):
                with self.subTest(func=name, values=values):
                    self.assertIs(getattr(m, name)(with_cycle(values, -1)), False)

    def test_empty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIs(getattr(m, name)(None), False)


if __name__ == "__main__":
    unittest.main()
