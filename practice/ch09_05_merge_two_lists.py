"""9.5 合併兩條排序好的 linked list【常考】

l1 和 l2 都已經由小到大排好，把它們合併成一條一樣由小到大的 linked list，
回傳頭節點。（LeetCode 21）

範例：
    1 → 3 → 5 和 2 → 4 → 6 → 8  →  1 → 2 → 3 → 4 → 5 → 6 → 8
    None 和 1 → 2                →  1 → 2
    None 和 None                 →  None

講義：09-linked-list.md
自我檢查：python3 scripts/check.py ch09_05
"""

from solutions.ch09_01_linked_list_basics import ListNode, build_list, to_list  # 9.1 的節點和工具


def merge_two_lists_copy(l1, l2):
    """最直覺：值倒進 Python list，排序後重建"""


def merge_two_lists(l1, l2):
    """解法一：dummy + tail，每次把比較小的那個節點接上去"""


def merge_two_lists_recursive(l1, l2):
    """解法二：遞迴，比較小的頭留下，它的 next 接上「剩下的合併結果」"""
