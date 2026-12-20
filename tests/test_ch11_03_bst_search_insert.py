import unittest

from tests.support import load

m = load("ch11_03_bst_search_insert")
T = m.TreeNode
SEARCH = ["search_bst", "search_bst_iterative"]


def sample():
    #       4
    #     ┌─┴─┐
    #     2   7
    #   ┌─┴─┐
    #   1   3
    return T(4, T(2, T(1), T(3)), T(7))


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


class TestSearchBST(unittest.TestCase):
    def test_found_returns_the_node(self):
        for name in SEARCH:
            root = sample()
            for val, node in ((4, root), (2, root.left), (3, root.left.right), (7, root.right)):
                with self.subTest(func=name, val=val):
                    self.assertIs(getattr(m, name)(root, val), node)

    def test_not_found(self):
        for name in SEARCH:
            for val in (0, 5, 8):
                with self.subTest(func=name, val=val):
                    self.assertIsNone(getattr(m, name)(sample(), val))

    def test_empty(self):
        for name in SEARCH:
            with self.subTest(func=name):
                self.assertIsNone(getattr(m, name)(None, 1))


class TestInsertBST(unittest.TestCase):
    def test_insert_keeps_order(self):
        with self.subTest(func="insert_bst"):
            root = sample()
            for val in (5, 0, 8, 6):
                self.assertIs(m.insert_bst(root, val), root)
            self.assertEqual(inorder(root), [0, 1, 2, 3, 4, 5, 6, 7, 8])
            self.assertEqual(root.right.left.val, 5)
            self.assertEqual(root.right.left.right.val, 6)

    def test_build_from_empty(self):
        with self.subTest(func="insert_bst"):
            root = None
            for val in (5, 3, 8, 1, 4, 9):
                root = m.insert_bst(root, val)
            self.assertEqual(root.val, 5)
            self.assertEqual(inorder(root), [1, 3, 4, 5, 8, 9])

    def test_insert_into_empty(self):
        with self.subTest(func="insert_bst"):
            root = m.insert_bst(None, 7)
            self.assertEqual((root.val, root.left, root.right), (7, None, None))


if __name__ == "__main__":
    unittest.main()
