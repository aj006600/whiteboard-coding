"""10.1 用 list 和 deque 實作 stack 和 queue【常考】

實作兩個 class：
    Stack（後進先出）：push、pop、peek、is_empty、size，底層用 Python list
    Queue（先進先出）：enqueue、dequeue、peek、is_empty、size，底層用 collections.deque
從空的 stack 或 queue 拿東西（pop、dequeue、peek）時 raise IndexError。

範例：
    s = Stack()，依序 push 1、2、3
    s.pop() → 3，s.peek() → 2，s.size() → 2
    q = Queue()，依序 enqueue 1、2、3
    q.dequeue() → 1，q.peek() → 2，q.size() → 2
"""

from collections import deque


# Stack：用 list，尾巴當最上面；append 和 pop() 都是 O(1)
class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)


# Queue：用 deque，尾巴進、頭出；append 和 popleft() 都是 O(1)
class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, x):
        self.items.append(x)

    def dequeue(self):
        if not self.items:
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def peek(self):
        if not self.items:
            raise IndexError("peek from empty queue")
        return self.items[0]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)
