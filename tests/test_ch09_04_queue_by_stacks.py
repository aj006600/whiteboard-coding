import unittest
from collections import deque

from tests.support import load

m = load("ch09_04_queue_by_stacks")
CLASSES = ["MyQueueNaive", "MyQueue"]


class TestQueueByStacks(unittest.TestCase):
    def test_example(self):
        for name in CLASSES:
            with self.subTest(func=name):
                q = getattr(m, name)()
                for x in (1, 2, 3):
                    q.push(x)
                self.assertEqual(q.peek(), 1)
                self.assertEqual(q.pop(), 1)
                self.assertEqual(q.pop(), 2)
                q.push(4)
                self.assertEqual(q.pop(), 3)
                self.assertEqual(q.pop(), 4)
                self.assertIs(q.empty(), True)

    def test_empty(self):
        for name in CLASSES:
            with self.subTest(func=name):
                q = getattr(m, name)()
                self.assertIs(q.empty(), True)
                q.push(0)
                self.assertIs(q.empty(), False)

    def test_interleaved_matches_deque(self):
        ops = [1, 2, "pop", 3, 4, "pop", 5, "pop", "pop", 6, "pop", "pop", 7, 8, "pop"]
        for name in CLASSES:
            with self.subTest(func=name):
                q = getattr(m, name)()
                model = deque()
                for op in ops:
                    if op == "pop":
                        self.assertEqual(q.peek(), model[0])
                        self.assertEqual(q.pop(), model.popleft())
                    else:
                        q.push(op)
                        model.append(op)
                    self.assertIs(q.empty(), not model)


if __name__ == "__main__":
    unittest.main()
