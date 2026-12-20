"""8.2 刪除指定值的節點【常考】

給一條 linked list 的頭節點 head 和一個值 val，刪掉所有值等於 val 的節點，
回傳新的頭節點。（LeetCode 203）

範例：
    1 → 2 → 6 → 3 → 6，val = 6  →  1 → 2 → 3
    6 → 6 → 1，val = 6          →  1
    7 → 7，val = 7              →  None
    None，val = 1               →  None
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


# 最直覺：先跳過開頭等於 val 的節點，再處理後面的
def remove_value_no_dummy(head, val):
    while head and head.val == val:
        head = head.next
    curr = head
    while curr and curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head


# 解法：dummy 節點接在頭前面，頭就跟其他節點一樣處理
def remove_value(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next
