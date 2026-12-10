import unittest

from tests.support import PrintCase, load

m = load("ch02_06_diamond")
FUNCS = ["diamond_loop", "diamond_mul"]


class TestDiamond(PrintCase):
    def test_n_3(self):
        expected = (
            "  *\n"
            " ***\n"
            "*****\n"
            " ***\n"
            "  *\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (3,), expected)

    def test_n_4(self):
        expected = (
            "   *\n"
            "  ***\n"
            " *****\n"
            "*******\n"
            " *****\n"
            "  ***\n"
            "   *\n"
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
