import unittest

from tests.support import load

m = load("ch05_03_char_count")
FUNCS = ["char_count_counter", "char_count_dict"]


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


if __name__ == "__main__":
    unittest.main()
