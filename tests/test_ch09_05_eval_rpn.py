import unittest

from tests.support import load

m = load("ch09_05_eval_rpn")
FUNCS = ["eval_rpn", "eval_rpn_dict"]


class TestEvalRPN(unittest.TestCase):
    def test_examples(self):
        cases = [
            (["2", "1", "+", "3", "*"], 9),
            (["4", "13", "5", "/", "+"], 6),
            (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
        ]
        for name in FUNCS:
            for tokens, want in cases:
                with self.subTest(func=name, tokens=tokens):
                    self.assertEqual(getattr(m, name)(tokens), want)

    def test_order_of_operands(self):
        for name in FUNCS:
            for tokens, want in ((["4", "2", "-"], 2), (["8", "2", "/"], 4), (["2", "8", "-"], -6)):
                with self.subTest(func=name, tokens=tokens):
                    self.assertEqual(getattr(m, name)(tokens), want)

    def test_division_truncates_toward_zero(self):
        for name in FUNCS:
            for tokens, want in ((["6", "-4", "/"], -1), (["-7", "2", "/"], -3), (["7", "2", "/"], 3), (["1", "3", "/"], 0)):
                with self.subTest(func=name, tokens=tokens):
                    self.assertEqual(getattr(m, name)(tokens), want)

    def test_single_and_negative_numbers(self):
        for name in FUNCS:
            for tokens, want in ((["42"], 42), (["-5"], -5), (["2", "-3", "*"], -6)):
                with self.subTest(func=name, tokens=tokens):
                    self.assertEqual(getattr(m, name)(tokens), want)


if __name__ == "__main__":
    unittest.main()
