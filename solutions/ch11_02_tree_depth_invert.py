"""11.2 二元樹的最大深度和翻轉【加分】

給一棵二元樹的根節點 root：
1. 回傳最大深度：從根走到最遠的葉子，路上有幾個節點。（LeetCode 104）
2. 把整棵樹左右翻轉（每個節點的左右小孩對調），回傳根節點。（LeetCode 226）

範例：
          1                      1
        ┌─┴─┐    翻轉成        ┌─┴─┐
        2   3                  3   2
      ┌─┴─┐                      ┌─┴─┐
      4   5                      5   4

    最大深度：3
    空樹（root 是 None）：深度 0，翻轉後還是 None
"""

from collections import deque

from solutions.ch11_01_tree_traversal import TreeNode, level_order  # 11.1 的節點和層序走訪


# 最大深度，解法一：遞迴，深度 = 1 + 左右子樹比較深的那邊
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# 最大深度，解法二：層序（BFS），數總共有幾層
def max_depth_bfs(root):
    if root is None:
        return 0
    depth = 0
    queue = deque([root])
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return depth


# 翻轉：遞迴，左右子樹各自翻好，再對調
def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
