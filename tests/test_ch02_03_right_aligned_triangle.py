import unittest

from tests.support import PrintCase, load

m = load("ch02_03_right_aligned_triangle")
FUNCS = ["right_aligned_loop", "right_aligned_mul"]


class TestRightAligned(PrintCase):
    def test_n_4(self):
        expected = (
            "   *\n"
            "  **\n"
            " ***\n"
            "****\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_n_1(self):
        expected = (
            "*\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (1,), expected)

    def test_n_0(self):
        expected = ""
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (0,), expected)


if __name__ == "__main__":
    unittest.main()
