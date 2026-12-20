"""8.8 刪除倒數第 n 個節點【加分】

給一條 linked list 的頭節點 head 和 n，刪掉倒數第 n 個節點，回傳頭節點。
n 一定介於 1 和節點數之間。（LeetCode 19）

範例：
    1 → 2 → 3 → 4 → 5，n = 2  →  1 → 2 → 3 → 5
    1 → 2 → 3 → 4 → 5，n = 5  →  2 → 3 → 4 → 5（刪的是頭）
    1，n = 1                  →  None
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


# 最直覺：先數長度，再從 dummy 走到要刪的前一個
def remove_nth_from_end_count(head, n):
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(length - n):
        prev = prev.next
    prev.next = prev.next.next
    return dummy.next


# 解法：fast 先走 n 步，再和 slow 一起走；fast 停在最後一個時，slow 停在要刪的前一個
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
