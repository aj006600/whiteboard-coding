import unittest

from tests.support import load

m = load("ch04_01_fizzbuzz")
FUNCS = ["fizzbuzz_if", "fizzbuzz_concat"]


class TestFizzBuzz(unittest.TestCase):
    def test_fifteen(self):
        want = ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                "11", "Fizz", "13", "14", "FizzBuzz"]
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(15), want)

    def test_small(self):
        for name in FUNCS:
            for n, want in {1: ["1"], 3: ["1", "2", "Fizz"], 5: ["1", "2", "Fizz", "4", "Buzz"]}.items():
                with self.subTest(func=name, n=n):
                    self.assertEqual(getattr(m, name)(n), want)

    def test_zero(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(0), [])

    def test_thirty(self):
        for name in FUNCS:
            with self.subTest(func=name):
                result = getattr(m, name)(30)
                self.assertEqual(len(result), 30)
                self.assertEqual(result[29], "FizzBuzz")
                self.assertEqual(result[24], "Buzz")
                self.assertEqual(result[26], "Fizz")
                self.assertEqual(result[22], "23")


if __name__ == "__main__":
    unittest.main()
