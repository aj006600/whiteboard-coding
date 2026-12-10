import unittest

from tests.support import load

m = load("ch03_02_climb_stairs_123")
FUNCS = ["climb3_recursive", "climb3_list", "climb3_three_vars"]


class TestClimbStairs123(unittest.TestCase):
    def test_small_n(self):
        cases = {3: 4, 4: 7, 5: 13, 10: 274}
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
        for name in ["climb3_list", "climb3_three_vars"]:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(30), 53798080)


if __name__ == "__main__":
    unittest.main()
