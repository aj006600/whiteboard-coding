import unittest

from tests.support import load

m = load("ch03_02_is_prime")
FUNCS = ["is_prime_basic", "is_prime_sqrt"]
SIEVE = ["primes_sieve"]


class TestIsPrime(unittest.TestCase):
    def test_primes(self):
        for name in FUNCS:
            for n in [2, 3, 5, 7, 11, 13, 97, 7919]:
                with self.subTest(func=name, n=n):
                    self.assertTrue(getattr(m, name)(n))

    def test_not_primes(self):
        for name in FUNCS:
            for n in [4, 9, 15, 25, 49, 100, 7917]:
                with self.subTest(func=name, n=n):
                    self.assertFalse(getattr(m, name)(n))

    def test_small_and_negative(self):
        for name in FUNCS:
            for n in [1, 0, -1, -7]:
                with self.subTest(func=name, n=n):
                    self.assertFalse(getattr(m, name)(n))

    def test_square_of_prime(self):
        # 根號 n 剛好是因數的情況：i * i <= n 的等號不能漏
        for name in FUNCS:
            for n in [4, 9, 25, 121]:
                with self.subTest(func=name, n=n):
                    self.assertFalse(getattr(m, name)(n))


class TestPrimesUpTo(unittest.TestCase):
    def test_normal(self):
        cases = {
            10: [2, 3, 5, 7],
            30: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29],
            11: [2, 3, 5, 7, 11],
        }
        for name in SIEVE:
            for n, want in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_edges(self):
        for name in SIEVE:
            for n, want in {2: [2], 1: [], 0: [], 3: [2, 3]}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_count_up_to_1000(self):
        for name in SIEVE:
            with self.subTest(func=name):
                self.assertEqual(len(getattr(m, name)(1000)), 168)


if __name__ == "__main__":
    unittest.main()
