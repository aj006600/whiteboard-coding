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
這章其他題目的 ListNode 和 build_list 都從 solutions/ch08_01_linked_list_basics.py 拿（練習檔也是），
所以這裡還沒寫完也不影響其他題。

講義：08-linked-list.md
自我檢查：python3 scripts/check.py ch08_01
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


def build_list_no_dummy(values):
    """最直覺：第一個節點特別處理，之後一路接在尾巴"""


def build_list(values):
    """解法：dummy 節點當假的頭，第一個節點就不用特別處理"""


def to_list(head):
    """走訪：node 從頭走到 None，把值收進 Python list"""


def list_length(head):
    """解法一：迴圈數節點"""


def list_length_recursive(head):
    """解法二：遞迴，長度 = 1 + 後面那段的長度"""
