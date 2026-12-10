import unittest

from tests.support import load

m = load("ch04_03_primes_up_to")
FUNCS = ["primes_basic", "primes_sieve"]


class TestPrimesUpTo(unittest.TestCase):
    def test_normal(self):
        cases = {
            10: [2, 3, 5, 7],
            30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29],
            11: [2, 3, 5, 7, 11],
        }
        for name in FUNCS:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_edges(self):
        for name in FUNCS:
            for n, want in {2: [2], 1: [], 0: [], 3: [2, 3]}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_count_up_to_1000(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(len(getattr(m, name)(1000)), 168)

    def test_is_prime_helper(self):
        with self.subTest(func="is_prime"):
            self.assertEqual([k for k in range(20) if m.is_prime(k)], [2, 3, 5, 7, 11, 13, 17, 19])


if __name__ == "__main__":
    unittest.main()
