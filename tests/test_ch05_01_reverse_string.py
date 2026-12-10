import unittest

from tests.support import load

m = load("ch05_01_reverse_string")
FUNCS = ["reverse_builtin", "reverse_loop", "reverse_two_pointers"]


class TestReverseString(unittest.TestCase):
    def test_normal(self):
        cases = {"hello": "olleh", "ab": "ba", "abc": "cba", "Hello, World!": "!dlroW ,olleH"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": "", "a": "a", "aa": "aa", " a ": " a ", "中文字": "字文中"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
