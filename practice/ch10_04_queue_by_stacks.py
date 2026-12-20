"""10.4 用兩個 stack 做 queue【常考】

只用 stack 的操作（從最上面放、從最上面拿、看最上面、看是不是空的），
做出一個先進先出的 queue：push 放到最後面、pop 拿走最前面並回傳、
peek 看最前面、empty 回傳是不是空的。（LeetCode 232）
pop、peek 只會在 queue 不是空的時候呼叫。

範例：
    依序 push 1、2、3
    peek() → 1，pop() → 1，pop() → 2
    push 4
    pop() → 3，pop() → 4，empty() → True

講義：10-stack-queue.md
自我檢查：python3 scripts/check.py ch10_04
"""


# 最直覺：一個 stack 的最上面永遠是最早進來的；push 時先倒到暫存的 stack 再倒回來，O(n)
class MyQueueNaive:
    def __init__(self):
        """建一個空的 queue，只用一個 list 當 stack"""

    def push(self, x):
        """把 x 放到最後面（這個版本可以是 O(n)）"""

    def pop(self):
        """拿走並回傳最前面的"""

    def peek(self):
        """回傳最前面的但不拿走"""

    def empty(self):
        """空的回傳 True"""


# 解法：in_stack 只管放、out_stack 只管拿；out_stack 空了才把 in_stack 整個倒過去，攤銷 O(1)
class MyQueue:
    def __init__(self):
        """建一個空的 queue，用兩個 list 當 stack"""

    def push(self, x):
        """把 x 放到最後面"""

    def pop(self):
        """拿走並回傳最前面的，攤銷 O(1)"""

    def peek(self):
        """回傳最前面的但不拿走，攤銷 O(1)"""

    def empty(self):
        """空的回傳 True"""

    def move(self):
        """out_stack 空了才把 in_stack 整個倒過去"""
