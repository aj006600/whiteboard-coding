import unittest

from tests.support import PrintCase, load

m = load("ch02_09_pascal_triangle")
ROWS_FUNCS = ["pascal_rows", "pascal_rows_comb"]


class TestPascalRows(unittest.TestCase):
    def test_five_rows(self):
        want = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        for name in ROWS_FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(5), want)

    def test_row_ten(self):
        for name in ROWS_FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(10)[-1], [1, 9, 36, 84, 126, 126, 84, 36, 9, 1])

    def test_edges(self):
        for name in ROWS_FUNCS:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(0), [])
                self.assertEqual(getattr(m, name)(1), [[1]])
                self.assertEqual(getattr(m, name)(2), [[1], [1, 1]])


class TestPrintPascal(PrintCase):
    def test_n_5(self):
        expected = (
            "    1\n"
            "   1 1\n"
            "  1 2 1\n"
            " 1 3 3 1\n"
            "1 4 6 4 1\n"
        )
        self.assertPrints(m.print_pascal, (5,), expected)

    def test_edges(self):
        self.assertPrints(m.print_pascal, (1,), "1\n")
        self.assertPrints(m.print_pascal, (0,), "")


if __name__ == "__main__":
    unittest.main()
