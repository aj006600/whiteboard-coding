import unittest

from tests.support import load

m = load("ch03_01_fizzbuzz")
FUNCS = ["fizzbuzz_if", "fizzbuzz_concat"]
LEAP = ["is_leap_bool"]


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


class TestLeapYear(unittest.TestCase):
    def test_divisible_by_4(self):
        for name in LEAP:
            for year in [2024, 1996, 2012, 4]:
                with self.subTest(func=name, year=year):
                    self.assertTrue(getattr(m, name)(year))

    def test_not_divisible_by_4(self):
        for name in LEAP:
            for year in [2023, 2019, 2001, 1]:
                with self.subTest(func=name, year=year):
                    self.assertFalse(getattr(m, name)(year))

    def test_centuries(self):
        cases = {1900: False, 2100: False, 1800: False, 2000: True, 1600: True, 2400: True}
        for name in LEAP:
            for year, want in cases.items():
                with self.subTest(func=name, year=year):
                    self.assertEqual(getattr(m, name)(year), want)


if __name__ == "__main__":
    unittest.main()
