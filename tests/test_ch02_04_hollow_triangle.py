import unittest

from tests.support import PrintCase, load

m = load("ch02_04_hollow_triangle")
FUNCS = ["hollow_triangle_loop", "hollow_triangle_mul"]
SQUARE = ["square_mul"]
HOLLOW_SQUARE = ["hollow_square_mul"]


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


class TestSquare(PrintCase):
    def test_solid(self):
        cases = {4: "****\n****\n****\n****\n", 1: "*\n", 0: ""}
        for name in SQUARE:
            for n, expected in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertPrints(getattr(m, name), (n,), expected)

    def test_hollow(self):
        cases = {
            4: "****\n*  *\n*  *\n****\n",
            5: "*****\n*   *\n*   *\n*   *\n*****\n",
            3: "***\n* *\n***\n",
            2: "**\n**\n",
            1: "*\n",
            0: "",
        }
        for name in HOLLOW_SQUARE:
            for n, expected in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertPrints(getattr(m, name), (n,), expected)


if __name__ == "__main__":
    unittest.main()
