"""9.4 反轉 linked list【常考】

給一條 singly linked list 的頭節點 head，把整條 list 反轉，回傳新的頭節點。

範例：
    1 → 2 → 3  反轉成  3 → 2 → 1
    空的 list（head 是 None）→ None
    只有一個節點 7 → 7

講義：09-linked-list.md
自我檢查：python3 scripts/check.py ch09_04
"""

from solutions.ch09_01_linked_list_basics import ListNode, build_list  # 9.1 的節點和建 list 的工具


def reverse_list_copy(head):
    """最直覺：把值倒進 Python list，再倒著建一條新的"""


def reverse_list_iterative(head):
    """解法一：迴圈，三個指標 prev、curr、nxt，原地把箭頭轉向"""


def reverse_list_recursive(head):
    """解法二：遞迴，先反轉後面，再把自己接到尾巴"""
