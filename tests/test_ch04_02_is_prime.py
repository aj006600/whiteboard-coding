import unittest

from tests.support import load

m = load("ch04_02_is_prime")
FUNCS = ["is_prime_basic", "is_prime_sqrt"]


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


if __name__ == "__main__":
    unittest.main()
