"""8.3 刪除排序 linked list 裡的重複值【常考】

給一條已經由小到大排好的 linked list，刪掉重複的值，讓每個值只留一個，
回傳頭節點。（LeetCode 83）

範例：
    1 → 1 → 2          →  1 → 2
    1 → 1 → 2 → 3 → 3  →  1 → 2 → 3
    2 → 2 → 2          →  2
    None               →  None

講義：08-linked-list.md
自我檢查：python3 scripts/check.py ch08_03
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


def remove_duplicates_seen(head):
    """最直覺：用 set 記住看過的值（沒排序也能用）"""


def remove_duplicates(head):
    """解法：排好序的話，重複的值一定相鄰；跟下一個一樣就跳過下一個"""
