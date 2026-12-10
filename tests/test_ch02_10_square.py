import unittest

from tests.support import PrintCase, load

m = load("ch02_10_square")
SOLID = ["square_loop", "square_mul"]
HOLLOW = ["hollow_square_loop", "hollow_square_mul"]


class TestSquare(PrintCase):
    def test_solid(self):
        cases = {4: "****\n****\n****\n****\n", 1: "*\n", 0: ""}
        for name in SOLID:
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
        for name in HOLLOW:
            for n, expected in cases.items():
                with self.subTest(func=name, n=n):
                    self.assertPrints(getattr(m, name), (n,), expected)


if __name__ == "__main__":
    unittest.main()
