"""10.1 二元樹的走訪【加分】

給一棵二元樹的根節點 root，回傳前序、中序、後序、層序走訪的值。

範例：
          1
        ┌─┴─┐
        2   3
      ┌─┴─┐
      4   5

    前序（根 → 左 → 右）：[1, 2, 4, 5, 3]
    中序（左 → 根 → 右）：[4, 2, 5, 1, 3]
    後序（左 → 右 → 根）：[4, 5, 2, 3, 1]
    層序（一層一層）：    [1, 2, 3, 4, 5]
    空樹（root 是 None）都回傳 []

講義：10-bonus.md
自我檢查：python3 scripts/check.py ch10_01
"""


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def preorder(root):
    """前序：根 → 左 → 右"""


def inorder(root):
    """中序：左 → 根 → 右"""


def postorder(root):
    """後序：左 → 右 → 根"""


def level_order(root):
    """對照：層序（BFS），用 queue 一層一層走"""
