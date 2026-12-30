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
<summary>思路</summary>

- **stack**：只在一端放和拿。list 的尾巴 `append`、`pop()` 都是 O(1)，所以把尾巴當成最上面。
- **queue**：一端放、另一端拿。list 的 `pop(0)` 要把後面全部往前搬，是 O(n)；`collections.deque` 的 `append`、`popleft()` 都是 O(1)。
- **空的時候**：先檢查再拿，raise 一個看得懂的 `IndexError`；`is_empty` 寫 `not self.items`，list 和 deque 都適用。
- **最常見的錯**：queue 用 list 的 `pop()` 從尾巴拿，就變成 stack 了；`peek` 寫成 `pop`，每看一次就少一個。

</details>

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

s = Stack()
for x in (1, 2, 3):
    s.push(x)
print(s.pop(), s.peek(), s.size(), s.is_empty())
```

<!-- output -->
```text
3 2 2 False
```
<!-- /output -->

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

q = Queue()
for x in (1, 2, 3):
    q.enqueue(x)
print(q.dequeue(), q.peek(), q.size(), q.is_empty())
```

<!-- output -->
```text
1 2 2 False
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
<summary>思路</summary>

- **規律**：「後開的先關」就是後進先出，用 stack。左括號 `append`；右括號時 stack 是空的、或 `pop()` 出來的不是對應的左括號，就是 False；全部讀完 stack 要是空的。
- **dict 配對**：`pairs = {")": "(", "]": "[", "}": "{"}` 記「右括號 → 左括號」，比寫一串 `if` 乾淨。
- **最常見的錯**：最後忘了檢查 stack 是不是空的，`"(("` 會被當成 True；只數數量（計數器）不知道順序，`"([)]"` 每種都一左一右，卻不是正確配對。

</details>

<details>
<summary>解法</summary>

**解法：堆疊**（O(n) 時間、O(n) 空間）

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

for s in ["()", "()[]{}", "([]{})", "([)]", "(]", "((", "", "]"]:
    print(repr(s), is_valid_stack(s))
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
<summary>思路</summary>

- **規律**：多一個 stack `mins`，和資料的 stack 一樣高，每一層記「從最底下到這一層為止的最小值」：push 時放 `min(x, 目前的最小值)`，pop 時兩個一起 pop，最小值永遠是 `mins[-1]`。
- **直覺解**：`get_min` 每次 `min(self.items)` 掃一遍，O(n)。
- **最常見的錯**：只用一個變數記最小值，最小值被 pop 掉之後就不知道第二小的是誰；pop 時忘了一起 pop `mins`。

</details>

<details>
<summary>解法</summary>

**解法：多一個 stack 記最小值**（每個操作 O(1)，多一個 stack 的 O(n) 空間）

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

s = MinStack()
for x in (5, 3, 7):
    s.push(x)
print(s.get_min(), s.pop(), s.pop(), s.get_min(), s.top())
```

<!-- output -->
```text
3 7 3 5 5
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
<summary>思路</summary>

- **規律**：一疊盤子整個倒到另一疊，順序就反過來了。`in_stack` 只管放，`out_stack` 只管拿；要拿的時候，`out_stack` 是空的才把 `in_stack` 整個倒過去。
- **攤銷 O(1)**：每個元素只會被倒一次，某一次 pop 可能要倒 n 個，但 n 次操作加起來還是 O(n)，平均每次 O(1)。
- **最常見的錯**：每次拿都把 `in_stack` 倒過去，後放的會疊到先放的上面；`empty` 只看一個 stack，兩個都空才是空的。

</details>

<details>
<summary>解法</summary>

**解法：兩個 stack 分工**（`push` O(1)，`pop`、`peek` 攤銷 O(1)）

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

q = MyQueue()
for x in (1, 2, 3):
    q.push(x)
first = [q.peek(), q.pop(), q.pop()]
q.push(4)
print(first, q.pop(), q.pop(), q.empty())
```

<!-- output -->
```text
[1, 1, 2] 3 4 True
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
<summary>思路</summary>

- **規律**：從左到右讀，數字就 push；遇到運算子就 pop 兩個數字出來算，結果 push 回去，最後 stack 剩下的那一個就是答案。
- **順序**：先 pop 出來的是右邊的數字，`b = pop()`、`a = pop()`，算 `a - b`。
- **最常見的錯**：除法用 `//`，負數會往負無窮捨去（`-6 // 4` 是 -2），題目要往 0 捨去，要寫 `int(a / b)`；用 `isdigit()` 判斷數字，`"-3"` 會被當成運算子。

</details>

<details>
<summary>解法</summary>

**解法：stack + if**（O(n) 時間、O(n) 空間）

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

for tokens in (["2", "1", "+", "3", "*"], ["4", "13", "5", "/", "+"], ["6", "-4", "/"]):
    print(eval_rpn(tokens))
```

<!-- output -->
```text
9
6
-1
```
<!-- /output -->

</details>
