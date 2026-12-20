"""8.1 建立和走訪 linked list【常考】

給一個 Python list，建出對應的 singly linked list，回傳頭節點；
再把 linked list 轉回 Python list、算出它有幾個節點。

範例：
    build_list([1, 2, 3])   → 1 → 2 → 3（回傳節點 1）
    build_list([])          → None
    to_list(1 → 2 → 3)      → [1, 2, 3]
    list_length(1 → 2 → 3)  → 3
    list_length(None)       → 0

ListNode 的 __repr__ 只是為了 print 時看得到整條 list，面試時不用寫。
這章其他題目的 ListNode 和 build_list 都從這個檔案拿。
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


# 最直覺：第一個節點特別處理，之後一路接在尾巴
def build_list_no_dummy(values):
    if not values:
        return None
    head = ListNode(values[0])
    tail = head
    for v in values[1:]:
        tail.next = ListNode(v)
        tail = tail.next
    return head


# 解法：dummy 節點當假的頭，第一個節點就不用特別處理
def build_list(values):
    dummy = ListNode(0)
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


# 走訪：node 從頭走到 None，把值收進 Python list
def to_list(head):
    vals = []
    node = head
    while node:
        vals.append(node.val)
        node = node.next
    return vals


# 解法一：迴圈數節點
def list_length(head):
    count = 0
    node = head
    while node:
        count += 1
        node = node.next
    return count


# 解法二：遞迴，長度 = 1 + 後面那段的長度
def list_length_recursive(head):
    if head is None:
        return 0
    return 1 + list_length_recursive(head.next)
