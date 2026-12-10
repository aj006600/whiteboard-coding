import unittest

from tests.support import load

m = load("ch08_03_valid_parentheses")

ROUND_ONLY = {
    "": True,
    "()": True,
    "(())": True,
    "()()": True,
    "(()())": True,
    "(": False,
    ")": False,
    ")(": False,
    "(()": False,
    "())": False,
    "())(()": False,
}

MIXED = {
    "[]": True,
    "{}": True,
    "()[]{}": True,
    "([]{})": True,
    "{[()()]}": True,
    "([)]": False,
    "(]": False,
    "{[}]": False,
    "((": False,
    "]": False,
    "[(])": False,
    "(){": False,
}


class TestValidParentheses(unittest.TestCase):
    def test_counter_round_brackets(self):
        for s, want in ROUND_ONLY.items():
            with self.subTest(func="is_valid_counter", s=s):
                self.assertEqual(m.is_valid_counter(s), want)

    def test_stack_round_brackets(self):
        for s, want in ROUND_ONLY.items():
            with self.subTest(func="is_valid_stack", s=s):
                self.assertEqual(m.is_valid_stack(s), want)

    def test_stack_mixed_brackets(self):
        for s, want in MIXED.items():
            with self.subTest(func="is_valid_stack", s=s):
                self.assertEqual(m.is_valid_stack(s), want)


if __name__ == "__main__":
    unittest.main()
