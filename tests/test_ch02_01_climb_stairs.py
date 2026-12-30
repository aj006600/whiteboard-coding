import unittest

from tests.support import load

m = load("ch02_01_climb_stairs")
FUNCS = ["climb_recursive", "climb_two_vars"]


class TestClimbStairs(unittest.TestCase):
    def test_small_n(self):
        cases = {3: 3, 4: 5, 5: 8, 10: 89}
        for name in FUNCS:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_base_cases(self):
        for name in FUNCS:
            for n, want in {1: 1, 2: 2}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_large_n(self):
        # 遞迴版太慢，只測兩個變數的版本
        self.assertEqual(m.climb_two_vars(45), 1836311903)


class TestFibonacci(unittest.TestCase):
    def test_sequence(self):
        first = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for name in ["fib_recursive", "fib_loop"]:
            for n, want in enumerate(first):
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_large_n(self):
        self.assertEqual(m.fib_loop(50), 12586269025)


class TestClimbStairs123(unittest.TestCase):
    FUNCS = ["climb3_list"]

    def test_small_n(self):
        cases = {3: 4, 4: 7, 5: 13, 10: 274}
        for name in self.FUNCS:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_base_cases(self):
        for name in self.FUNCS:
            for n, want in {1: 1, 2: 2}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_large_n(self):
        self.assertEqual(m.climb3_list(30), 53798080)


if __name__ == "__main__":
    unittest.main()
