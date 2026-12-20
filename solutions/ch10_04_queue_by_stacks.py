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
"""


# 最直覺：一個 stack 的最上面永遠是最早進來的；push 時先倒到暫存的 stack 再倒回來，O(n)
class MyQueueNaive:
    def __init__(self):
        self.stack = []

    def push(self, x):
        temp = []
        while self.stack:
            temp.append(self.stack.pop())
        self.stack.append(x)
        while temp:
            self.stack.append(temp.pop())

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def empty(self):
        return not self.stack


# 解法：in_stack 只管放、out_stack 只管拿；out_stack 空了才把 in_stack 整個倒過去，攤銷 O(1)
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        self.move()
        return self.out_stack.pop()

    def peek(self):
        self.move()
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack

    def move(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
