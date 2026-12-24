# 第 9 章 Stack 和 Queue【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 9.1 | [用 list 和 deque 實作 stack 和 queue](#91-用-list-和-deque-實作-stack-和-queue常考) | 【常考】 |
| 9.2 | [括號配對](#92-括號配對常考) | 【常考】 |
| 9.3 | [最小值 stack](#93-最小值-stack常考) | 【常考】 |
| 9.4 | [用兩個 stack 做 queue](#94-用兩個-stack-做-queue常考) | 【常考】 |
| 9.5 | [後綴運算式求值](#95-後綴運算式求值常考) | 【常考】 |

---

## 9.1 用 list 和 deque 實作 stack 和 queue【常考】

<!-- solution: ch09_01_stack_queue -->

> 練習：[`practice/ch09_01_stack_queue.py`](practice/ch09_01_stack_queue.py) · 自我檢查：`python3 scripts/check.py ch09_01`

### 題目

實作兩個 class。從空的 stack 或 queue 拿東西（`pop`、`dequeue`、`peek`）時 raise `IndexError`。

| class | 方法 | 規則 |
|---|---|---|
| `Stack` | `push(x)`、`pop()`、`peek()`、`is_empty()`、`size()` | 後進先出：最後放進去的最先拿出來 |
| `Queue` | `enqueue(x)`、`dequeue()`、`peek()`、`is_empty()`、`size()` | 先進先出：最早放進去的最先拿出來 |

依序放進 1、2、3 之後：stack 的 `pop()` 拿到 3，queue 的 `dequeue()` 拿到 1。`peek()` 只看不拿。

<details>
<summary>解法</summary>

**Stack：用 list**（每個操作 O(1)）

```python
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
```

**Queue：用 deque**（每個操作 O(1)）

```python
from collections import deque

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
```

```python
s = Stack()
for x in (1, 2, 3):
    s.push(x)
print(s.pop(), s.peek(), s.size(), s.is_empty())
q = Queue()
for x in (1, 2, 3):
    q.enqueue(x)
print(q.dequeue(), q.peek(), q.size(), q.is_empty())
```

<!-- output -->
```text
3 2 2 False
1 2 2 False
```
<!-- /output -->

<!-- verify: error IndexError -->

```python
s = Stack()
print(s.is_empty(), s.size())
s.pop()
```

<!-- output -->
```text
True 0
IndexError: pop from empty stack
```
<!-- /output -->

</details>

---

## 9.2 括號配對【常考】

<!-- solution: ch09_02_valid_parentheses -->

> 練習：[`practice/ch09_02_valid_parentheses.py`](practice/ch09_02_valid_parentheses.py) · 自我檢查：`python3 scripts/check.py ch09_02`

### 題目

字串 `s` 只包含 `()[]{}` 這六種字元，判斷括號是不是正確配對：每個左括號都要被**同種類**的右括號關起來，而且**後開的要先關**。（LeetCode 20）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"()"` | `True` | |
| `"()[]{}"` | `True` | 一組一組並排 |
| `"([]{})"` | `True` | 巢狀 |
| `"([)]"` | `False` | `[` 還沒關，`)` 就來了 |
| `"(]"` | `False` | 種類不對 |
| `""` | `True` | 空字串 |

<details>
<summary>解法</summary>

**解法一（直覺，只能處理圓括號）：計數器**（O(n) 時間、O(1) 空間）

```python
def is_valid_counter(s):
    count = 0
    for ch in s:
        if ch == "(":
            count += 1
        elif ch == ")":
            count -= 1
            if count < 0:
                return False
    return count == 0
```

**解法二：堆疊**（三種括號都能處理；O(n) 時間、O(n) 空間）

```python
def is_valid_stack(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

```python
for s in ["()", "()[]{}", "([]{})", "([)]", "(]", "((", "", "]"]:
    print(repr(s), is_valid_stack(s))
print(is_valid_counter("(())"), is_valid_counter("(()"), is_valid_counter(")("))
```

<!-- output -->
```text
'()' True
'()[]{}' True
'([]{})' True
'([)]' False
'(]' False
'((' False
'' True
']' False
True False False
```
<!-- /output -->

</details>

---

## 9.3 最小值 stack【常考】

<!-- solution: ch09_03_min_stack -->

> 練習：[`practice/ch09_03_min_stack.py`](practice/ch09_03_min_stack.py) · 自我檢查：`python3 scripts/check.py ch09_03`

### 題目

設計一個 stack，除了 `push(x)`、`pop()`、`top()`，還要有 `get_min()` 回傳目前 stack 裡最小的值，而且 `get_min` 要 O(1)。`pop`、`top`、`get_min` 只會在 stack 不是空的時候呼叫；`pop` 回傳拿掉的值。（LeetCode 155）

| 操作 | 回傳 | 之後的 stack（左邊是最底下） |
|---|---|---|
| push 5、push 3、push 7 | | `[5, 3, 7]` |
| `get_min()` | `3` | `[5, 3, 7]` |
| `pop()` | `7` | `[5, 3]` |
| `pop()` | `3` | `[5]` |
| `get_min()` | `5` | `[5]` |

<details>
<summary>解法</summary>

**最直覺：每次掃一遍**（`get_min` O(n)，其他 O(1)）

```python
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
```

**解法：多一個 stack 記最小值**（面試的主解；每個操作 O(1)，多一個 stack 的 O(n) 空間）

```python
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
```

```python
for cls in (MinStackScan, MinStack):
    s = cls()
    for x in (5, 3, 7):
        s.push(x)
    print(cls.__name__, s.get_min(), s.pop(), s.pop(), s.get_min(), s.top())
```

<!-- output -->
```text
MinStackScan 3 7 3 5 5
MinStack 3 7 3 5 5
```
<!-- /output -->

</details>

---

## 9.4 用兩個 stack 做 queue【常考】

<!-- solution: ch09_04_queue_by_stacks -->

> 練習：[`practice/ch09_04_queue_by_stacks.py`](practice/ch09_04_queue_by_stacks.py) · 自我檢查：`python3 scripts/check.py ch09_04`

### 題目

只能用 stack 的操作（從最上面放 `append`、從最上面拿 `pop()`、看最上面 `[-1]`、看是不是空的），做出一個 queue：`push(x)` 放到最後面、`pop()` 拿走並回傳最前面的、`peek()` 看最前面的、`empty()` 回傳是不是空的。`pop`、`peek` 只會在 queue 不是空的時候呼叫。（LeetCode 232）

| 操作 | 回傳 |
|---|---|
| push 1、push 2、push 3 | |
| `peek()` | `1` |
| `pop()` | `1` |
| `pop()` | `2` |
| push 4 | |
| `pop()` | `3` |
| `pop()` | `4` |
| `empty()` | `True` |

<details>
<summary>解法</summary>

**最直覺：push 時倒過去再倒回來**（`push` O(n)，`pop`、`peek` O(1)）

```python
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
```

**解法：兩個 stack 分工**（面試的主解；`push` O(1)，`pop`、`peek` 攤銷 O(1)）

```python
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
```

```python
for cls in (MyQueueNaive, MyQueue):
    q = cls()
    for x in (1, 2, 3):
        q.push(x)
    first = [q.peek(), q.pop(), q.pop()]
    q.push(4)
    print(cls.__name__, first, q.pop(), q.pop(), q.empty())
```

<!-- output -->
```text
MyQueueNaive [1, 1, 2] 3 4 True
MyQueue [1, 1, 2] 3 4 True
```
<!-- /output -->

</details>

---

## 9.5 後綴運算式求值【常考】

<!-- solution: ch09_05_eval_rpn -->

> 練習：[`practice/ch09_05_eval_rpn.py`](practice/ch09_05_eval_rpn.py) · 自我檢查：`python3 scripts/check.py ch09_05`

### 題目

`tokens` 是一個**後綴運算式**（逆波蘭表示法：運算子寫在它的兩個數字**後面**），算出結果。運算子只有 `+ - * /`，數字可能是負的；除法要**往 0 的方向捨去**。運算式一定合法，也不會除以 0。（LeetCode 150）

| 輸入 | 一般的寫法 | 輸出 |
|---|---|---|
| `["2", "1", "+", "3", "*"]` | `(2 + 1) * 3` | `9` |
| `["4", "13", "5", "/", "+"]` | `4 + 13 / 5` | `6` |
| `["6", "-4", "/"]` | `6 / -4` | `-1` |

<details>
<summary>解法</summary>

**解法一：stack + if**（面試的主解；O(n) 時間、O(n) 空間）

```python
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(t))
    return stack.pop()
```

**解法二：運算子查 dict**（O(n) 時間、O(n) 空間）

```python
def eval_rpn_dict(tokens):
    ops = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: int(a / b),
    }
    stack = []
    for t in tokens:
        if t in ops:
            b = stack.pop()
            a = stack.pop()
            stack.append(ops[t](a, b))
        else:
            stack.append(int(t))
    return stack.pop()
```

```python
examples = [
    ["2", "1", "+", "3", "*"],
    ["4", "13", "5", "/", "+"],
    ["6", "-4", "/"],
    ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"],
]
for tokens in examples:
    print(eval_rpn(tokens), eval_rpn_dict(tokens))
```

<!-- output -->
```text
9 9
6 6
-1 -1
22 22
```
<!-- /output -->

</details>
