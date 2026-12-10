import unittest

from tests.support import load

m = load("ch05_06_count_vowels")
FUNCS = ["count_vowels_loop", "count_vowels_builtin"]


class TestCountVowels(unittest.TestCase):
    def test_normal(self):
        cases = {"hello": 2, "Hello World": 3, "programming": 3, "Apple": 2}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": 0, "rhythm": 0, "AEIOU": 5, "aeiou": 5, "  ": 0, "123!": 0}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
