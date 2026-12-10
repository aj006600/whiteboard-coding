import unittest

from tests.support import load

m = load("ch09_02_tree_traversal")
T = m.TreeNode


def sample():
    #       1
    #     ┌─┴─┐
    #     2   3
    #   ┌─┴─┐
    #   4   5
    return T(1, T(2, T(4), T(5)), T(3))


def left_chain():
    # 3 ← 2 ← 1 一路往左
    return T(1, T(2, T(3)))


class TestTreeTraversal(unittest.TestCase):
    def test_sample_tree(self):
        cases = {
            "preorder": [1, 2, 4, 5, 3],
            "inorder": [4, 2, 5, 1, 3],
            "postorder": [4, 5, 2, 3, 1],
            "level_order": [1, 2, 3, 4, 5],
        }
        for name, want in cases.items():
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(sample()), want)

    def test_empty_tree(self):
        for name in ["preorder", "inorder", "postorder", "level_order"]:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(None), [])

    def test_single_node(self):
        for name in ["preorder", "inorder", "postorder", "level_order"]:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(T(7)), [7])

    def test_left_chain(self):
        cases = {
            "preorder": [1, 2, 3],
            "inorder": [3, 2, 1],
            "postorder": [3, 2, 1],
            "level_order": [1, 2, 3],
        }
        for name, want in cases.items():
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(left_chain()), want)


if __name__ == "__main__":
    unittest.main()
