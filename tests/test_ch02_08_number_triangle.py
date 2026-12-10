import unittest

from tests.support import PrintCase, load

m = load("ch02_08_number_triangle")
FUNCS = ["number_triangle_loop", "number_triangle_accumulate"]


class TestNumberTriangle(PrintCase):
    def test_n_4(self):
        expected = (
            "1\n"
            "12\n"
            "123\n"
            "1234\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (4,), expected)

    def test_n_9(self):
        expected = (
            "1\n"
            "12\n"
            "123\n"
            "1234\n"
            "12345\n"
            "123456\n"
            "1234567\n"
            "12345678\n"
            "123456789\n"
        )
        for name in FUNCS:
            with self.subTest(func=name):
                self.assertPrints(getattr(m, name), (9,), expected)

    def test_n_1(self):
        expected = (
            "1\n"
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
