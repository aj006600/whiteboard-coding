import unittest

from tests.support import PrintCase, load

m = load("ch01_01_right_triangle")
FUNCS = ["right_triangle_loop", "right_triangle_mul"]
INVERTED = ["inverted_triangle_mul"]
RIGHT_ALIGNED = ["right_aligned_mul"]


class TestRightTriangle(PrintCase):
    def test_n_4(self):
        expected = (
            "*\n"
            "**\n"
            "***\n"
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


class TestInvertedTriangle(PrintCase):
    def test_n_4(self):
        expected = (
            "****\n"
            "***\n"
            "**\n"
            "*\n"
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


class TestRightAligned(PrintCase):
    def test_n_4(self):
        expected = (
            "   *\n"
            "  **\n"
            " ***\n"
            "****\n"
        )
        for name in RIGHT_ALIGNED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_n_1(self):
        expected = (
            "*\n"
        )
        for name in RIGHT_ALIGNED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (1,), expected)

    def test_n_0(self):
        expected = ""
        for name in RIGHT_ALIGNED:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (0,), expected)


if __name__ == "__main__":
    unittest.main()
