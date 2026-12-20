"""11.1 二元樹的走訪【加分】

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
"""

from collections import deque


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 前序：根 → 左 → 右
def preorder(root):
    if root is None:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)


# 中序：左 → 根 → 右
def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


# 後序：左 → 右 → 根
def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.val]


# 對照：層序（BFS），用 queue 一層一層走
def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result
