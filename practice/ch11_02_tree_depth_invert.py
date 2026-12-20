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

講義：11-bonus.md
自我檢查：python3 scripts/check.py ch11_02
"""

from solutions.ch11_01_tree_traversal import TreeNode, level_order  # 11.1 的節點和層序走訪


def max_depth(root):
    """最大深度，解法一：遞迴，深度 = 1 + 左右子樹比較深的那邊"""


def max_depth_bfs(root):
    """最大深度，解法二：層序（BFS），數總共有幾層"""


def invert_tree(root):
    """翻轉：遞迴，左右子樹各自翻好，再對調"""
