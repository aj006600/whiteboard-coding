import unittest

from tests.support import load

m = load("ch05_08_compress_string")
FUNCS = ["compress_concat", "compress_list"]


class TestCompressString(unittest.TestCase):
    def test_normal(self):
        cases = {"aaabb": "a3b2", "aabcccccaaa": "a2b1c5a3", "abc": "a1b1c1", "aabaa": "a2b1a2"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)

    def test_edges(self):
        cases = {"": "", "a": "a1", "aaaaaaaaaaaa": "a12", "aA": "a1A1"}
        for name in FUNCS:
            for s, want in cases.items():
                with self.subTest(func=name, s=s):
                    self.assertEqual(getattr(m, name)(s), want)


if __name__ == "__main__":
    unittest.main()
