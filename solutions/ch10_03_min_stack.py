"""10.3 最小值 stack【常考】

設計一個 stack，除了 push、pop、top，還要能用 get_min() 拿到目前 stack 裡最小的值。
（LeetCode 155）pop、top、get_min 只會在 stack 不是空的時候呼叫；pop 回傳拿掉的值。

範例：
    依序 push 5、3、7
    get_min() → 3
    pop() → 7，pop() → 3
    get_min() → 5
"""


# 最直覺：get_min 每次用 min() 掃過整個 stack，O(n)
class MinStackScan:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return min(self.items)


# 解法：多一個 stack 記「到這一層為止的最小值」，get_min 是 O(1)
class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, x):
        self.items.append(x)
        if self.mins:
            self.mins.append(min(x, self.mins[-1]))
        else:
            self.mins.append(x)

    def pop(self):
        self.mins.pop()
        return self.items.pop()

    def top(self):
        return self.items[-1]

    def get_min(self):
        return self.mins[-1]
