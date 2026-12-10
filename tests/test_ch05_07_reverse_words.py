import unittest

from tests.support import load

m = load("ch05_07_reverse_words")
FUNCS = ["reverse_words_builtin", "reverse_words_manual"]


class TestReverseWords(unittest.TestCase):
    def test_normal(self):
        cases = {"the sky is blue": "blue is sky the", "hello world": "world hello", "I love Python": "Python love I"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_extra_spaces(self):
        cases = {"  hello world  ": "world hello", "a good   example": "example good a", " one ": "one"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": "", "   ": "", "word": "word"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
