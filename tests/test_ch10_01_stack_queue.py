import unittest

from tests.support import load

m = load("ch10_01_stack_queue")


class TestStack(unittest.TestCase):
    def test_last_in_first_out(self):
        with self.subTest(func="Stack"):
            s = m.Stack()
            for x in (1, 2, 3):
                s.push(x)
            self.assertEqual(s.size(), 3)
            self.assertEqual(s.peek(), 3)
            self.assertEqual(s.pop(), 3)
            self.assertEqual(s.pop(), 2)
            s.push(4)
            self.assertEqual([s.pop(), s.pop()], [4, 1])

    def test_peek_does_not_remove(self):
        with self.subTest(func="Stack"):
            s = m.Stack()
            s.push("a")
            self.assertEqual(s.peek(), "a")
            self.assertEqual(s.peek(), "a")
            self.assertEqual(s.size(), 1)

    def test_empty(self):
        with self.subTest(func="Stack"):
            s = m.Stack()
            self.assertIs(s.is_empty(), True)
            self.assertEqual(s.size(), 0)
            s.push(0)
            self.assertIs(s.is_empty(), False)
            s.pop()
            self.assertIs(s.is_empty(), True)
            with self.assertRaises(IndexError):
                s.pop()
            with self.assertRaises(IndexError):
                s.peek()


class TestQueue(unittest.TestCase):
    def test_first_in_first_out(self):
        with self.subTest(func="Queue"):
            q = m.Queue()
            for x in (1, 2, 3):
                q.enqueue(x)
            self.assertEqual(q.size(), 3)
            self.assertEqual(q.peek(), 1)
            self.assertEqual(q.dequeue(), 1)
            self.assertEqual(q.dequeue(), 2)
            q.enqueue(4)
            self.assertEqual([q.dequeue(), q.dequeue()], [3, 4])

    def test_peek_does_not_remove(self):
        with self.subTest(func="Queue"):
            q = m.Queue()
            q.enqueue("a")
            q.enqueue("b")
            self.assertEqual(q.peek(), "a")
            self.assertEqual(q.peek(), "a")
            self.assertEqual(q.size(), 2)

    def test_empty(self):
        with self.subTest(func="Queue"):
            q = m.Queue()
            self.assertIs(q.is_empty(), True)
            self.assertEqual(q.size(), 0)
            q.enqueue(0)
            self.assertIs(q.is_empty(), False)
            q.dequeue()
            self.assertIs(q.is_empty(), True)
            with self.assertRaises(IndexError):
                q.dequeue()
            with self.assertRaises(IndexError):
                q.peek()


if __name__ == "__main__":
    unittest.main()
