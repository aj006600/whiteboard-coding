import unittest

from tests.support import load

m = load("ch11_02_tree_depth_invert")
T = m.TreeNode
DEPTH = ["max_depth", "max_depth_bfs"]


def sample():
    #       1
    #     ┌─┴─┐
    #     2   3
    #   ┌─┴─┐
    #   4   5
    return T(1, T(2, T(4), T(5)), T(3))


def levels(root):
    """Level order without relying on the code under test."""
    out, queue = [], [root] if root else []
    while queue:
        node = queue.pop(0)
        out.append(node.val)
        queue += [child for child in (node.left, node.right) if child]
    return out


class TestMaxDepth(unittest.TestCase):
    def test_trees(self):
        cases = [
            (sample(), 3),
            (T(7), 1),
            (T(1, T(2, T(3, T(4)))), 4),
            (T(1, None, T(2, None, T(3))), 3),
            (T(1, T(2), T(3, T(4, None, T(5)))), 4),
        ]
        for name in DEPTH:
            for root, want in cases:
                with self.subTest(func=name, want=want):
                    self.assertEqual(getattr(m, name)(root), want)

    def test_empty(self):
        for name in DEPTH:
            with self.subTest(func=name):
                self.assertEqual(getattr(m, name)(None), 0)


class TestInvertTree(unittest.TestCase):
    def test_sample(self):
        with self.subTest(func="invert_tree"):
            root = sample()
            got = m.invert_tree(root)
            self.assertIs(got, root)
            self.assertEqual(levels(got), [1, 3, 2, 5, 4])
            self.assertEqual(got.right.left.val, 5)

    def test_one_side(self):
        with self.subTest(func="invert_tree"):
            got = m.invert_tree(T(1, T(2, T(3))))
            self.assertIsNone(got.left)
            self.assertEqual(got.right.val, 2)
            self.assertEqual(got.right.right.val, 3)

    def test_twice_is_original(self):
        with self.subTest(func="invert_tree"):
            got = m.invert_tree(m.invert_tree(sample()))
            self.assertEqual(levels(got), [1, 2, 3, 4, 5])

    def test_empty_and_single(self):
        with self.subTest(func="invert_tree"):
            self.assertIsNone(m.invert_tree(None))
            self.assertEqual(levels(m.invert_tree(T(7))), [7])


if __name__ == "__main__":
    unittest.main()
