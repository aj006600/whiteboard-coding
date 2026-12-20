"""8.3 刪除排序 linked list 裡的重複值【常考】

給一條已經由小到大排好的 linked list，刪掉重複的值，讓每個值只留一個，
回傳頭節點。（LeetCode 83）

範例：
    1 → 1 → 2          →  1 → 2
    1 → 1 → 2 → 3 → 3  →  1 → 2 → 3
    2 → 2 → 2          →  2
    None               →  None
"""

from solutions.ch08_01_linked_list_basics import ListNode, build_list  # 8.1 的節點和建 list 的工具


# 最直覺：用 set 記住看過的值（沒排序也能用）
def remove_duplicates_seen(head):
    seen = set()
    prev = None
    curr = head
    while curr:
        if curr.val in seen:
            prev.next = curr.next
        else:
            seen.add(curr.val)
            prev = curr
        curr = curr.next
    return head


# 解法：排好序的話，重複的值一定相鄰；跟下一個一樣就跳過下一個
def remove_duplicates(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head
