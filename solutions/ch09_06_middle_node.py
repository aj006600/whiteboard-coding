"""9.6 找中間節點【常考】

給一條 linked list 的頭節點 head，回傳中間的節點；
節點有偶數個時，回傳中間偏右的那一個。（LeetCode 876）

範例：
    1 → 2 → 3 → 4 → 5  →  節點 3
    1 → 2 → 3 → 4      →  節點 3（中間有 2 和 3，回傳偏右的 3）
    7                  →  節點 7
    None               →  None
"""

from solutions.ch09_01_linked_list_basics import ListNode, build_list  # 9.1 的節點和建 list 的工具


# 最直覺：先數有幾個，再從頭走一半
def middle_node_count(head):
    n = 0
    node = head
    while node:
        n += 1
        node = node.next
    node = head
    for _ in range(n // 2):
        node = node.next
    return node


# 解法：快慢指標，fast 一次走兩步、slow 一次走一步
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
