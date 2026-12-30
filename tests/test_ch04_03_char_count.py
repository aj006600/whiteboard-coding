import unittest

from tests.support import load

m = load("ch04_03_char_count")
FUNCS = ["char_count_dict"]
VOWELS = ["count_vowels_loop"]


class TestCharCount(unittest.TestCase):
    def test_normal(self):
        cases = {
            "banana": {"b": 1, "a": 3, "n": 2},
            "hello": {"h": 1, "e": 1, "l": 2, "o": 1},
        }
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_case_and_spaces(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)("aA a"), {"a": 2, "A": 1, " ": 1})

    def test_edges(self):
        for name in FUNCS:
            for s, want in {"": {}, "z": {"z": 1}, "zzz": {"z": 3}}.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_returns_plain_dict(self):
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertIs(type(getattr(m, name)("ab")), dict)


class TestCountVowels(unittest.TestCase):
    def test_normal(self):
        cases = {"hello": 2, "Hello World": 3, "programming": 3, "Apple": 2}
        for name in VOWELS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": 0, "rhythm": 0, "AEIOU": 5, "aeiou": 5, "  ": 0, "123!": 0}
        for name in VOWELS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
