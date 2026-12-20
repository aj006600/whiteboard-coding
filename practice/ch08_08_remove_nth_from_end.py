"""8.8 刪除倒數第 n 個節點【加分】

給一條 linked list 的頭節點 head 和 n，刪掉倒數第 n 個節點，回傳頭節點。
n 一定介於 1 和節點數之間。（LeetCode 19）

範例：
    1 → 2 → 3 → 4 → 5，n = 2  →  1 → 2 → 3 → 5
    1 → 2 → 3 → 4 → 5，n = 5  →  2 → 3 → 4 → 5（刪的是頭）
    1，n = 1                  →  None

講義：08-linked-list.md
自我檢查：python3 scripts/check.py ch08_08
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


def remove_nth_from_end_count(head, n):
    """最直覺：先數長度，再從 dummy 走到要刪的前一個"""


def remove_nth_from_end(head, n):
    """解法：fast 先走 n 步，再和 slow 一起走；fast 停在最後一個時，slow 停在要刪的前一個"""
