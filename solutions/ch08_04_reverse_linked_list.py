"""8.4 反轉 linked list【常考】

給一條 singly linked list 的頭節點 head，把整條 list 反轉，回傳新的頭節點。

範例：
    1 → 2 → 3  反轉成  3 → 2 → 1
    空的 list（head 是 None）→ None
    只有一個節點 7 → 7
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


# 解法：迴圈，三個指標 prev、curr、nxt，原地把箭頭轉向
def reverse_list_iterative(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
