import unittest

from tests.support import load

m = load("ch09_03_min_stack")
CLASSES = ["MinStackScan", "MinStack"]


class TestMinStack(unittest.TestCase):
    def test_example(self):
        for name in CLASSES:
            with self.subTest(func=name):
                s = getattr(m, name)()
                for x in (5, 3, 7):
                    s.push(x)
                self.assertEqual(s.get_min(), 3)
                self.assertEqual(s.top(), 7)
                self.assertEqual(s.pop(), 7)
                self.assertEqual(s.get_min(), 3)
                self.assertEqual(s.pop(), 3)
                self.assertEqual(s.get_min(), 5)

    def test_repeated_minimum(self):
        for name in CLASSES:
            with self.subTest(func=name):
                s = getattr(m, name)()
                for x in (2, 1, 1, 3):
                    s.push(x)
                self.assertEqual(s.get_min(), 1)
                s.pop()
                s.pop()
                self.assertEqual(s.get_min(), 1)
                s.pop()
                self.assertEqual(s.get_min(), 2)

    def test_negative_and_increasing(self):
        for name in CLASSES:
            with self.subTest(func=name):
                s = getattr(m, name)()
                for x in (-2, 0, -3):
                    s.push(x)
                self.assertEqual(s.get_min(), -3)
                s.pop()
                self.assertEqual(s.get_min(), -2)
                self.assertEqual(s.top(), 0)

    def test_matches_min_after_every_step(self):
        ops = [4, 7, 2, "pop", 9, 1, 1, "pop", 5, "pop", "pop", "pop", 0, "pop"]
        for name in CLASSES:
            with self.subTest(func=name):
                s = getattr(m, name)()
                model = []
                for op in ops:
                    if op == "pop":
                        self.assertEqual(s.pop(), model.pop())
                    else:
                        s.push(op)
                        model.append(op)
                    if model:
                        self.assertEqual(s.get_min(), min(model))
                        self.assertEqual(s.top(), model[-1])


if __name__ == "__main__":
    unittest.main()
