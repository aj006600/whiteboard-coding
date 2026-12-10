import unittest

from tests.support import PrintCase, load

m = load("ch02_07_hollow_triangle")
FUNCS = ["hollow_triangle_loop", "hollow_triangle_mul"]


class TestHollowTriangle(PrintCase):
    def test_n_5(self):
        expected = (
            "*\n"
            "**\n"
            "* *\n"
            "*  *\n"
            "*****\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (5,), expected)

    def test_n_3(self):
        expected = (
            "*\n"
            "**\n"
            "***\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (3,), expected)

    def test_n_2(self):
        expected = (
            "*\n"
            "**\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (2,), expected)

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
