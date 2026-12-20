"""8.5 合併兩條排序好的 linked list【常考】

l1 和 l2 都已經由小到大排好，把它們合併成一條一樣由小到大的 linked list，
回傳頭節點。（LeetCode 21）

範例：
    1 → 3 → 5 和 2 → 4 → 6 → 8  →  1 → 2 → 3 → 4 → 5 → 6 → 8
    None 和 1 → 2                →  1 → 2
    None 和 None                 →  None
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list, to_list  # 8.1 的節點和工具


# 最直覺：值倒進 Python list，排序後重建
def merge_two_lists_copy(l1, l2):
    return build_list(sorted(to_list(l1) + to_list(l2)))


# 解法一：dummy + tail，每次把比較小的那個節點接上去
def merge_two_lists(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next


# 解法二：遞迴，比較小的頭留下，它的 next 接上「剩下的合併結果」
def merge_two_lists_recursive(l1, l2):
    if l1 is None:
        return l2
    if l2 is None:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_lists_recursive(l1.next, l2)
        return l1
    l2.next = merge_two_lists_recursive(l1, l2.next)
    return l2
