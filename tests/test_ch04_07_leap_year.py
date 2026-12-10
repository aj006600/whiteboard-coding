import unittest

from tests.support import load

m = load("ch04_07_leap_year")
FUNCS = ["is_leap_if", "is_leap_bool"]


class TestLeapYear(unittest.TestCase):
    def test_divisible_by_4(self):
        for name in FUNCS:
            for year in [2024, 1996, 2012, 4]:
                with self.subTest(func=name, year=year):
                    self.assertTrue(getattr(m, name)(year))

    def test_not_divisible_by_4(self):
        for name in FUNCS:
            for year in [2023, 2019, 2001, 1]:
                with self.subTest(func=name, year=year):
                    self.assertFalse(getattr(m, name)(year))

    def test_centuries(self):
        cases = {1900: False, 2100: False, 1800: False, 2000: True, 1600: True, 2400: True}
        for name in FUNCS:
            for year, want in cases.items():
                with self.subTest(func=name, year=year):
                    self.assertEqual(getattr(m, name)(year), want)


if __name__ == "__main__":
    unittest.main()
