"""9.1 反轉 linked list【加分】

給一條 singly linked list 的頭節點 head，把整條 list 反轉，回傳新的頭節點。

範例：
    1 → 2 → 3  反轉成  3 → 2 → 1
    空的 list（head 是 None）→ None
    只有一個節點 7 → 7

ListNode 的 __repr__ 只是為了 print 時看得到整條 list，面試時不用寫。

講義：09-bonus.md
自我檢查：python3 scripts/check.py ch09_01
"""


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        vals = []
        node = self
        while node:
            vals.append(str(node.val))
            node = node.next
        return " → ".join(vals)


def reverse_list_copy(head):
    """最直覺：把值倒進 Python list，再倒著建一條新的"""


def reverse_list_iterative(head):
    """解法一：迴圈，三個指標 prev、curr、nxt，原地把箭頭轉向"""


def reverse_list_recursive(head):
    """解法二：遞迴，先反轉後面，再把自己接到尾巴"""
