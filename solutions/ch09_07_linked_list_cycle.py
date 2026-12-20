"""9.7 判斷 linked list 有沒有環【常考】

給一條 linked list 的頭節點 head，最後一個節點的 next 可能接回前面的某個節點，
形成一個環。有環回傳 True，沒有回傳 False。（LeetCode 141）

範例：
    3 → 2 → 0 → -4，-4 的 next 接回 2  →  True
    1 → 2，2 的 next 接回 1            →  True
    1 → 2 → 3（最後是 None）           →  False
    None                               →  False
"""

from solutions.ch09_01_linked_list_basics import ListNode, build_list  # 9.1 的節點和建 list 的工具


# 最直覺：用 set 記住走過的節點（存節點本身，不是值）
def has_cycle_seen(head):
    seen = set()
    node = head
    while node:
        if node in seen:
            return True
        seen.add(node)
        node = node.next
    return False


# 解法：快慢指標，有環的話 fast 一定會從後面追上 slow
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
