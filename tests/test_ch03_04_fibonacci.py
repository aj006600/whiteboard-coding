import unittest

from tests.support import load

m = load("ch03_04_fibonacci")
FUNCS = ["fib_recursive", "fib_loop"]


class TestFibonacci(unittest.TestCase):
    def test_sequence(self):
        first = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for name in FUNCS:
            for n, want in enumerate(first):
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_large_n(self):
        self.assertEqual(m.fib_loop(50), 12586269025)


if __name__ == "__main__":
    unittest.main()
