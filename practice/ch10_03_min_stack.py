"""10.3 最小值 stack【常考】

設計一個 stack，除了 push、pop、top，還要能用 get_min() 拿到目前 stack 裡最小的值。
（LeetCode 155）pop、top、get_min 只會在 stack 不是空的時候呼叫；pop 回傳拿掉的值。

範例：
    依序 push 5、3、7
    get_min() → 3
    pop() → 7，pop() → 3
    get_min() → 5

講義：10-stack-queue.md
自我檢查：python3 scripts/check.py ch10_03
"""


# 最直覺：get_min 每次用 min() 掃過整個 stack，O(n)
class MinStackScan:
    def __init__(self):
        """建一個空的 stack"""

    def push(self, x):
        """把 x 放到最上面"""

    def pop(self):
        """拿走並回傳最上面的"""

    def top(self):
        """回傳最上面的但不拿走"""

    def get_min(self):
        """回傳目前最小的值（這個版本可以掃過整個 stack）"""


# 解法：多一個 stack 記「到這一層為止的最小值」，get_min 是 O(1)
class MinStack:
    def __init__(self):
        """建一個空的 stack（還需要什麼？）"""

    def push(self, x):
        """把 x 放到最上面"""

    def pop(self):
        """拿走並回傳最上面的"""

    def top(self):
        """回傳最上面的但不拿走"""

    def get_min(self):
        """回傳目前最小的值，要 O(1)"""
