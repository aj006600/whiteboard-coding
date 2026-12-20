import unittest

from tests.support import PrintCase, load

m = load("ch02_02_pyramid")
FUNCS = ["pyramid_loop", "pyramid_mul"]
INVERTED = ["inverted_pyramid_mul"]


class TestPyramid(PrintCase):
    def test_n_4(self):
        expected = (
            "   *\n"
            "  ***\n"
            " *****\n"
            "*******\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_n_2(self):
        expected = (
            " *\n"
            "***\n"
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


class TestInvertedPyramid(PrintCase):
    def test_n_4(self):
        expected = (
            "*******\n"
            " *****\n"
            "  ***\n"
            "   *\n"
        )
        for name in INVERTED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_n_1(self):
        expected = (
            "*\n"
        )
        for name in INVERTED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (1,), expected)

    def test_n_0(self):
        expected = ""
        for name in INVERTED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (0,), expected)


if __name__ == "__main__":
    unittest.main()
