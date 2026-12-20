# 第 10 章 Stack 和 Queue【常考】

> **一句話重點**：stack 是**後進先出**（疊盤子，只能從最上面拿），queue 是**先進先出**（排隊，後面進、前面出）。Python 用 list 當 stack（`append`、`pop()`），用 `collections.deque` 當 queue（`append`、`popleft()`），放和拿都是 O(1)。看到「配對、最近一個還沒處理的、復原上一步」想 stack；看到「先來先處理、一層一層往外」想 queue。

| | stack | queue |
|---|---|---|
| 順序 | 後進先出（LIFO, last in first out） | 先進先出（FIFO, first in first out） |
| 生活的例子 | 疊盤子、瀏覽器的上一頁、編輯器的復原 | 排隊、印表機的列印工作 |
| Python | list：`append` 放、`pop()` 拿 | `collections.deque`：`append` 放、`popleft()` 拿 |
| 放、拿的時間 | O(1) | O(1) |
| 這份講義裡的題目 | 10.1–10.5 | 10.1、10.4，還有二元樹的層序走訪（12.1） |

這章每一題開口前幾乎都要問同一組問題：

| 問什麼 | 為什麼 |
|---|---|
| 可以直接用 list、deque，還是要自己實作？ | 有的題目考的就是實作本身（10.1、10.4） |
| 空的時候 pop、peek 要怎樣？ | 回傳 `None`、raise 錯誤，還是題目保證不會發生 |
| `pop` 要回傳拿掉的值嗎？ | LeetCode 有些題目的 `pop` 不回傳；自己寫的話回傳比較好用 |
| 每個操作都要 O(1) 嗎？ | 決定能不能接受偶爾 O(n) 的操作（10.3、10.4 的重點） |

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 10.1 | [用 list 和 deque 實作 stack 和 queue](#101-用-list-和-deque-實作-stack-和-queue常考) | 【常考】 | stack 在 list 尾巴放、尾巴拿；queue 用 deque 尾巴放、`popleft()` 從頭拿；空的時候 raise `IndexError` |
| 10.2 | [括號配對](#102-括號配對常考) | 【常考】 | 左括號 push，右括號 pop 出來比對是不是同一種；最後 stack 要是空的 |
| 10.3 | [最小值 stack](#103-最小值-stack常考) | 【常考】 | 多一個 stack 記「到這一層為止的最小值」，和資料一起 push、一起 pop |
| 10.4 | [用兩個 stack 做 queue](#104-用兩個-stack-做-queue常考) | 【常考】 | `in_stack` 只管放、`out_stack` 只管拿；`out_stack` 空了才把 `in_stack` 整個倒過去，攤銷 O(1) |
| 10.5 | [後綴運算式求值](#105-後綴運算式求值常考) | 【常考】 | 數字 push；遇到運算子 pop 兩個，**先 pop 的是右邊**；除法往 0 捨去用 `int(a / b)` |

---

## 10.1 用 list 和 deque 實作 stack 和 queue【常考】

<!-- solution: ch10_01_stack_queue -->

> 練習：[`practice/ch10_01_stack_queue.py`](practice/ch10_01_stack_queue.py) · 自我檢查：`python3 scripts/check.py ch10_01`

### 1. 題目

實作兩個 class。從空的 stack 或 queue 拿東西（`pop`、`dequeue`、`peek`）時 raise `IndexError`。

| class | 方法 | 規則 |
|---|---|---|
| `Stack` | `push(x)`、`pop()`、`peek()`、`is_empty()`、`size()` | 後進先出：最後放進去的最先拿出來 |
| `Queue` | `enqueue(x)`、`dequeue()`、`peek()`、`is_empty()`、`size()` | 先進先出：最早放進去的最先拿出來 |

依序放進 1、2、3 之後：stack 的 `pop()` 拿到 3，queue 的 `dequeue()` 拿到 1。`peek()` 只看不拿。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- `peek` 只看不拿，看完 `size` 不變。
- Python list 的 `pop()` 是從**尾巴**拿：當 stack 剛好，當 queue 就拿錯一端了（錯誤 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 空的時候 `pop`、`peek` 要怎樣？ | 回傳 `None` 的話，和「放進去的就是 `None`」分不清 | raise `IndexError`，跟 list 的 `pop()` 一樣 |
| 可以直接用 list、deque 嗎？ | 有的面試官要你用 linked list 自己做（追問 2） | 可以 |
| 有容量上限嗎？ | 有的話 push 前要檢查滿了沒 | 沒有 |

</details>

### 3. 規律與做法

- **stack** 只在一端放和拿。list 的尾巴放、拿都是 O(1)（`append`、`pop()`），所以把**尾巴當成最上面**。
- **queue** 一端放、另一端拿。用 list 的話，`append` 放到尾巴沒問題，但從頭拿的 `pop(0)` 要把後面所有元素往前搬一格，是 O(n)。`collections.deque` 兩端放、拿都是 O(1)：`append` 放到尾巴、`popleft()` 從頭拿。
- 包成 class 的好處是只開放該有的操作，用的人沒辦法從中間插隊；空的時候先檢查，raise 一個看得懂的 `IndexError`。

| 操作 | list | deque |
|---|---|---|
| 尾巴放 `append` | O(1) | O(1) |
| 尾巴拿 `pop()` | O(1) | O(1) |
| 從頭拿 | `pop(0)`：O(n) | `popleft()`：O(1) |
| 拿中間的 `[i]` | O(1) | O(n)（兩端是 O(1)） |

```python
from collections import deque

nums = [1, 2, 3]
print(nums.pop(), nums)
d = deque([1, 2, 3])
print(d.popleft(), d)
```

<!-- output -->
```text
3 [1, 2]
1 deque([2, 3])
```
<!-- /output -->

### 4. 程式

**Stack：用 list**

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

**Queue：用 deque**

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

`is_empty` 寫 `not self.items`：空的 list 和空的 deque 都是 False，`not` 之後是 True。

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

空的時候拿東西，會得到自己寫的錯誤訊息：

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

### 5. 複雜度

| 操作 | `Stack`（list） | `Queue`（deque） |
|---|---|---|
| 放（`push`、`enqueue`） | O(1) | O(1) |
| 拿（`pop`、`dequeue`） | O(1) | O(1) |
| `peek`、`is_empty`、`size` | O(1) | O(1) |
| 空間 | O(n) | O(n) |

**一句話怎麼講**：「兩個 class 的每個操作都是 O(1)：stack 只動 list 的尾巴；queue 用 deque，從頭拿也是 O(1)。如果 queue 用 list 的 `pop(0)`，每次都要把後面的元素往前搬，會變成 O(n)。」

> 細節：list 的 `append` 偶爾要搬到更大的一塊記憶體，嚴格說是「攤銷 O(1)」，意思見 [10.4](#104-用兩個-stack-做-queue常考)。面試時說 O(1) 就可以。

### 6. 常見錯誤

**錯誤 1：queue 用 list 的 `pop()` 拿**

<details>
<summary>程式和執行結果</summary>

```python
class QueueFromTail:
    def __init__(self):
        self.items = []

    def enqueue(self, x):
        self.items.append(x)

    def dequeue(self):
        return self.items.pop()

q = QueueFromTail()
for x in (1, 2, 3):
    q.enqueue(x)
print(q.dequeue(), q.dequeue(), q.dequeue())
```

<!-- output -->
```text
3 2 1
```
<!-- /output -->

放和拿都在尾巴，變成 stack 了，拿出來的順序是反的。要從頭拿：list 的 `pop(0)`（O(n)），或 deque 的 `popleft()`（O(1)）。

</details>

**錯誤 2：`peek` 寫成 `pop`**

<details>
<summary>程式和執行結果</summary>

```python
class StackPeekPops:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def peek(self):
        return self.items.pop()

    def size(self):
        return len(self.items)

s = StackPeekPops()
s.push(1)
s.push(2)
print(s.peek(), s.peek(), s.size())
```

<!-- output -->
```text
2 1 0
```
<!-- /output -->

每看一次就少一個，看兩次 stack 就空了。`peek` 要用 `self.items[-1]`，只看不拿。

</details>

**錯誤 3：拿 deque 跟 `[]` 比**

<details>
<summary>程式和執行結果</summary>

```python
from collections import deque

class QueueEmptyCheck:
    def __init__(self):
        self.items = deque()

    def is_empty(self):
        return self.items == []

q = QueueEmptyCheck()
print(q.is_empty(), deque() == [], not deque())
```

<!-- output -->
```text
False False True
```
<!-- /output -->

deque 和 list 是不同的型別，`==` 永遠是 False，空的 queue 被說成不是空的。判斷空的直接寫 `not self.items`，list 和 deque 都適用。

</details>

### 7. 追問與變化題

**追問 1：Python 已經有 list 和 deque，為什麼還要自己包一個 class？**

<details>
<summary>答案</summary>

面試想看的是你懂不懂後進先出、先進先出，以及空的時候怎麼處理。實務上直接用 list、deque 也完全可以；包成 class 的好處是：

- 只開放該有的操作，用的人不會不小心從中間拿東西。
- 空的時候錯誤訊息清楚（`pop from empty stack`），不是一個看不出原因的 `list index out of range`。
- 之後要換底層（例如換成 linked list），呼叫它的程式不用改。

</details>

**追問 2：不用 list、deque，用 linked list 做 queue？**

<details>
<summary>答案</summary>

跟 [9.1](09-linked-list.md#91-建立和走訪-linked-list常考) 的追問一樣多存一個 `tail`：從 `tail` 放、從 `head` 拿，兩端都是 O(1)。

```python
class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, x):
        node = Node(x)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def dequeue(self):
        if self.head is None:
            raise IndexError("dequeue from empty queue")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        return node.val

q = LinkedQueue()
for x in (1, 2, 3):
    q.enqueue(x)
print(q.dequeue(), q.dequeue())
q.enqueue(4)
print(q.dequeue(), q.dequeue(), q.head, q.tail)
```

<!-- output -->
```text
1 2
3 4 None None
```
<!-- /output -->

拿走最後一個節點時，`tail` 也要設回 `None`；不然下一次 `enqueue` 會接在已經被拿走的節點後面，`head` 還是 `None`，新放的東西就拿不到了。

</details>

---

## 10.2 括號配對【常考】

<!-- solution: ch10_02_valid_parentheses -->

> 練習：[`practice/ch10_02_valid_parentheses.py`](practice/ch10_02_valid_parentheses.py) · 自我檢查：`python3 scripts/check.py ch10_02`

### 1. 題目

字串 `s` 只包含 `()[]{}` 這六種字元，判斷括號是不是正確配對：每個左括號都要被**同種類**的右括號關起來，而且**後開的要先關**。（LeetCode 20）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `"()"` | `True` | |
| `"()[]{}"` | `True` | 一組一組並排 |
| `"([]{})"` | `True` | 巢狀 |
| `"([)]"` | `False` | `[` 還沒關，`)` 就來了 |
| `"(]"` | `False` | 種類不對 |
| `""` | `True` | 空字串 |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- **數量對不代表配對對**：`"([)]"` 每種括號都是一左一右，但順序交錯，是 False。所以不能只數數量。
- 右括號出現時，要檢查的是**最近一個還沒關的**左括號，不是第一個。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只有一種括號，還是三種？ | 只有 `()` 時用計數器就夠 | 三種 |
| 字串裡會有括號以外的字元嗎？ | 有的話要跳過（追問 1） | 只有括號 |
| 空字串算 True 嗎？ | 邊界 | True |

</details>

### 3. 規律與做法

「後開的先關」就是**後進先出（LIFO）**，正好是 stack 的特性。Python 用 list 當 stack：`append` 放到最上面、`pop()` 拿走最上面。

- 讀到左括號：`append` 進 stack。
- 讀到右括號：stack 是空的（沒有可以配的）→ False；`pop()` 出來的不是對應的左括號 → False。
- 全部讀完：stack 要是空的，不然代表有左括號沒關。
- 用一個 dict `pairs` 記「右括號 → 對應的左括號」，比寫一串 `if` 乾淨。

### 4. 程式

**解法一（直覺，只能處理圓括號）：計數器**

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

**解法二：堆疊**（三種括號都能處理）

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

- `if not stack or stack.pop() != pairs[ch]`：`or` 是短路運算，stack 空的時候前半就成立，**不會執行後面的 `pop()`**，所以不會對空 list `pop`。
- 最後 `return not stack`：空 list 是 False，`not` 之後是 True。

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 計數器（只有 `()`） | O(n) | O(1) |
| 堆疊 | O(n)（每個字元 push、pop 各最多一次） | O(n)（全部都是左括號時） |

**一句話怎麼講**：「每個字元只會進出 stack 各一次，時間 O(n)；最壞全部是左括號，stack 要存 n 個，空間 O(n)。」

### 6. 常見錯誤

**錯誤 1：最後忘了檢查 stack 是不是空的**

<details>
<summary>程式和執行結果</summary>

```python
def is_valid_no_final_check(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return True

print(is_valid_no_final_check("(("), is_valid_stack("(("))
```

<!-- output -->
```text
True False
```
<!-- /output -->

只有左括號時，迴圈裡完全沒有回傳 False 的機會。最後一定要確認全部都關起來了。

</details>

**錯誤 2：沒檢查 stack 是空的就 `pop()`**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def is_valid_pop_empty(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack

print(is_valid_pop_empty("()"))
print(is_valid_pop_empty(")"))
```

<!-- output -->
```text
True
IndexError: pop from empty list
```
<!-- /output -->

字串以右括號開頭時，stack 還是空的。測試一定要有 `")"`、`"]"` 這種邊界。

</details>

**錯誤 3：三種括號各自用計數器**

<details>
<summary>程式和執行結果</summary>

```python
def is_valid_three_counters(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    counts = {"(": 0, "[": 0, "{": 0}
    for ch in s:
        if ch in pairs:
            counts[pairs[ch]] -= 1
            if counts[pairs[ch]] < 0:
                return False
        else:
            counts[ch] += 1
    return counts["("] == 0 and counts["["] == 0 and counts["{"] == 0

print(is_valid_three_counters("([)]"), is_valid_stack("([)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

計數器只知道「數量」，不知道「順序」。`"([)]"` 每種都一左一右，計數器說 True，其實是錯的。

</details>

### 7. 追問與變化題

**追問 1：字串裡有其他字元，例如 `"f(a[0]) + {b}"`？**

<details>
<summary>答案</summary>

只處理括號，其他字元跳過：左括號另外用一個集合判斷，不能再用 `else` 把所有字元都 `append`。

```python
def is_valid_with_text(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(is_valid_with_text("f(a[0]) + {b}"), is_valid_with_text("f(a[0)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

</details>

**追問 2：只有 `()`，最少要補幾個括號才會配對正確？**（LeetCode 921）

<details>
<summary>答案</summary>

計數器的延伸：遇到多出來的 `)`（沒有左括號可以配）就記一次「要補一個 `(`」；最後還沒關的 `(` 每個也要補一個 `)`。

```python
def min_add_to_make_valid(s):
    open_count = 0
    need = 0
    for ch in s:
        if ch == "(":
            open_count += 1
        elif open_count > 0:
            open_count -= 1
        else:
            need += 1
    return need + open_count

print(min_add_to_make_valid("())"), min_add_to_make_valid("((("), min_add_to_make_valid("()))(("))
```

<!-- output -->
```text
1 3 4
```
<!-- /output -->

</details>

**追問 3：可以一直把 `"()"`、`"[]"`、`"{}"` 刪掉，看最後是不是空字串嗎？**

<details>
<summary>答案</summary>

可以，答案是對的：

```python
def is_valid_replace(s):
    while "()" in s or "[]" in s or "{}" in s:
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
    return s == ""

print(is_valid_replace("([]{})"), is_valid_replace("([)]"))
```

<!-- output -->
```text
True False
```
<!-- /output -->

但每一輪 `replace` 要 O(n)，最壞要刪 n/2 輪（例如很深的巢狀），整體 O(n²)。面試可以當成第一個想法講出來，再改成 stack 的 O(n)。

</details>

---

## 10.3 最小值 stack【常考】

<!-- solution: ch10_03_min_stack -->

> 練習：[`practice/ch10_03_min_stack.py`](practice/ch10_03_min_stack.py) · 自我檢查：`python3 scripts/check.py ch10_03`

### 1. 題目

設計一個 stack，除了 `push(x)`、`pop()`、`top()`，還要有 `get_min()` 回傳目前 stack 裡最小的值，而且 `get_min` 要 O(1)。`pop`、`top`、`get_min` 只會在 stack 不是空的時候呼叫；`pop` 回傳拿掉的值。（LeetCode 155）

| 操作 | 回傳 | 之後的 stack（左邊是最底下） |
|---|---|---|
| push 5、push 3、push 7 | | `[5, 3, 7]` |
| `get_min()` | `3` | `[5, 3, 7]` |
| `pop()` | `7` | `[5, 3]` |
| `pop()` | `3` | `[5]` |
| `get_min()` | `5` | `[5]` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 難的地方在**最小值被 pop 掉之後**：要馬上知道剩下的裡面最小的是誰。
- `get_min` 只看不拿。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| `get_min` 一定要 O(1) 嗎？ | 不用的話，`min()` 掃一遍就好 | 要（這題的重點） |
| 空的時候呼叫怎麼辦？ | 要不要 raise | 題目保證不會 |
| 會有重複的最小值嗎？ | 只記一個變數、或只在變小時記錄，遇到重複就容易錯 | 會 |

</details>

### 3. 規律與做法

- **最直覺**：`get_min` 用 `min(self.items)`，每次掃整個 stack，O(n)。
- 只用一個變數記最小值不夠：最小值被 pop 掉之後，不知道第二小的是誰（錯誤 1）。
- **多一個 stack `mins`**：`mins` 和資料的 stack 一樣高，每一層記的是「從最底下到這一層為止的最小值」。push 時放 `min(x, 目前的最小值)`，pop 時兩個一起 pop，最小值永遠是 `mins[-1]`。
- 這招靠的是 stack 的特性：下面的元素一定比上面的晚離開，所以「到這一層為止的最小值」在這一層被 pop 之前都不會變。

```python
s = MinStack()
for x in (5, 3, 7, 2):
    s.push(x)
    print("push", x, "items", s.items, "mins", s.mins)
```

<!-- output -->
```text
push 5 items [5] mins [5]
push 3 items [5, 3] mins [5, 3]
push 7 items [5, 3, 7] mins [5, 3, 3]
push 2 items [5, 3, 7, 2] mins [5, 3, 3, 2]
```
<!-- /output -->

### 4. 程式

**最直覺：每次掃一遍**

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

**解法：多一個 stack 記最小值**（面試的主解）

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

### 5. 複雜度

| 寫法 | `push` | `pop` | `get_min` | 空間 |
|---|---|---|---|---|
| 每次掃一遍 | O(1) | O(1) | O(n) | O(n) |
| 多一個 stack | O(1) | O(1) | O(1) | O(n)（多一個一樣高的 stack） |

**一句話怎麼講**：「每個操作都只動兩個 stack 的最上面，全部 O(1)；代價是多一個一樣高的 stack，用空間換時間。」

### 6. 常見錯誤

**錯誤 1：只用一個變數記最小值**

<details>
<summary>程式和執行結果</summary>

```python
class MinStackOneVar:
    def __init__(self):
        self.items = []
        self.min_val = None

    def push(self, x):
        self.items.append(x)
        if self.min_val is None or x < self.min_val:
            self.min_val = x

    def pop(self):
        return self.items.pop()

    def get_min(self):
        return self.min_val

s = MinStackOneVar()
s.push(5)
s.push(3)
s.pop()
print(s.get_min(), s.items)
```

<!-- output -->
```text
3 [5]
```
<!-- /output -->

3 已經被 pop 掉了，`get_min` 還是回傳 3。一個變數只記得「最小的是誰」，不記得「它被拿走之後換誰」。

</details>

**錯誤 2：`pop` 時忘了一起 pop `mins`**

<details>
<summary>程式和執行結果</summary>

```python
class MinStackForgetPop:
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
        return self.items.pop()

    def get_min(self):
        return self.mins[-1]

s = MinStackForgetPop()
s.push(5)
s.push(3)
s.pop()
print(s.get_min(), s.items, s.mins)
```

<!-- output -->
```text
3 [5] [5, 3]
```
<!-- /output -->

`items` 只剩 5，`mins` 卻還是兩層，兩個 stack 的高度對不起來。push 和 pop 都要兩個一起動。

</details>

### 7. 追問與變化題

**追問 1：`mins` 可以不要每一層都放嗎？**

<details>
<summary>答案</summary>

可以：只在 x **小於或等於**目前最小值時才放進 `mins`；pop 時，拿掉的值等於 `mins[-1]` 才 pop `mins`。最壞情況（一直變小）還是 O(n) 空間，但通常省很多。

```python
class MinStackLean:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, x):
        self.items.append(x)
        if not self.mins or x <= self.mins[-1]:
            self.mins.append(x)

    def pop(self):
        x = self.items.pop()
        if x == self.mins[-1]:
            self.mins.pop()
        return x

    def get_min(self):
        return self.mins[-1]

s = MinStackLean()
for x in (5, 3, 7, 3):
    s.push(x)
print(s.mins)
s.pop()
print(s.get_min(), s.mins)
```

<!-- output -->
```text
[5, 3, 3]
3 [5, 3]
```
<!-- /output -->

「等於」不能漏。重複的最小值只記一次的話，pop 掉其中一個就把它從 `mins` 拿走了：

<!-- verify: error IndexError -->

```python
class MinStackLeanStrict:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, x):
        self.items.append(x)
        if not self.mins or x < self.mins[-1]:
            self.mins.append(x)

    def pop(self):
        x = self.items.pop()
        if x == self.mins[-1]:
            self.mins.pop()
        return x

    def get_min(self):
        return self.mins[-1]

s = MinStackLeanStrict()
s.push(2)
s.push(2)
s.pop()
print(s.items, s.mins)
print(s.get_min())
```

<!-- output -->
```text
[2] []
IndexError: list index out of range
```
<!-- /output -->

stack 裡還有一個 2，`mins` 卻已經空了。

</details>

**追問 2：只用一個 stack 做得到嗎？**

<details>
<summary>答案</summary>

可以，每一層放一個 tuple：（值, 到這一層為止的最小值）。本質上和兩個 stack 一樣，只是綁在一起，不會有高度對不起來的問題。

```python
class MinStackPairs:
    def __init__(self):
        self.items = []

    def push(self, x):
        current_min = min(x, self.items[-1][1]) if self.items else x
        self.items.append((x, current_min))

    def pop(self):
        return self.items.pop()[0]

    def top(self):
        return self.items[-1][0]

    def get_min(self):
        return self.items[-1][1]

s = MinStackPairs()
for x in (5, 3, 7):
    s.push(x)
print(s.items)
print(s.get_min(), s.pop(), s.pop(), s.get_min())
```

<!-- output -->
```text
[(5, 5), (3, 3), (7, 3)]
3 7 3 5
```
<!-- /output -->

</details>

---

## 10.4 用兩個 stack 做 queue【常考】

<!-- solution: ch10_04_queue_by_stacks -->

> 練習：[`practice/ch10_04_queue_by_stacks.py`](practice/ch10_04_queue_by_stacks.py) · 自我檢查：`python3 scripts/check.py ch10_04`

### 1. 題目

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

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 方法名稱照 LeetCode 叫 `push`、`pop`，但行為是 queue：`pop` 拿的是**最早**放進去的。
- 只能用 stack 的操作：不能 `pop(0)`，也不能用 deque。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 放和拿哪個比較頻繁？ | 決定讓放比較慢還是拿比較慢 | 差不多 |
| 每一次都要快，還是平均快就好？ | 主解是平均 O(1)，偶爾有一次 O(n)（追問 2） | 平均快就好 |
| 空的時候 `pop`？ | 要不要 raise | 題目保證不會 |

</details>

### 3. 規律與做法

- 把一疊盤子整個倒到另一疊，順序會**反過來**：原本在最底下（最早放的）變成最上面。這就是用 stack 做出 queue 的關鍵。
- **最直覺**：只維持一個 stack，讓它的最上面永遠是最早進來的。每次 push 都先把全部倒到暫存的 stack、放新的、再全部倒回來。push 是 O(n)，pop、peek 是 O(1)。
- **兩個 stack 分工**：`in_stack` 只管放，`out_stack` 只管拿。要拿的時候，`out_stack` 是空的才把 `in_stack` **整個**倒過去；`out_stack` 還有東西時不要倒，它最上面就是最早的。
- 每個元素一輩子只會被倒一次：放進 `in_stack` 一次、倒到 `out_stack` 一次、從 `out_stack` 拿走一次。某一次 pop 可能要倒 n 個，但 n 次操作加起來還是 O(n)，平均每次 O(1)，這叫**攤銷 O(1)**：

```python
q = MyQueue()
for x in range(1, 6):
    q.push(x)
for _ in range(5):
    moved = 0 if q.out_stack else len(q.in_stack)
    print("pop", q.pop(), "這次倒了", moved, "個")
```

<!-- output -->
```text
pop 1 這次倒了 5 個
pop 2 這次倒了 0 個
pop 3 這次倒了 0 個
pop 4 這次倒了 0 個
pop 5 這次倒了 0 個
```
<!-- /output -->

### 4. 程式

**最直覺：push 時倒過去再倒回來**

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

**解法：兩個 stack 分工**（面試的主解）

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

`move` 給 `pop` 和 `peek` 共用；`out_stack` 還有東西時什麼都不做。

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

### 5. 複雜度

| 寫法 | `push` | `pop`、`peek` | 空間 |
|---|---|---|---|
| 最直覺 | O(n) | O(1) | O(n) |
| 兩個 stack | O(1) | 攤銷 O(1)，最壞的一次 O(n) | O(n) |

**一句話怎麼講**：「push 只放進 `in_stack`，O(1)；pop 偶爾要把 `in_stack` 整個倒過去，但每個元素只會被倒一次，n 次操作總共 O(n)，平均每次 O(1)。」

### 6. 常見錯誤

**錯誤 1：每次拿都把 `in_stack` 倒過去**

<details>
<summary>程式和執行結果</summary>

```python
class MyQueueAlwaysMove:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        while self.in_stack:
            self.out_stack.append(self.in_stack.pop())
        return self.out_stack.pop()

q = MyQueueAlwaysMove()
q.push(1)
q.push(2)
print(q.pop())
q.push(3)
print(q.pop(), q.pop())
```

<!-- output -->
```text
1
3 2
```
<!-- /output -->

拿走 1 之後 `out_stack` 還有 2；這時又把 3 倒過去，3 疊在 2 上面，就比 2 先被拿走了。`out_stack` 空了才能倒。

</details>

**錯誤 2：`empty` 只看一個 stack**

<details>
<summary>程式和執行結果</summary>

```python
class MyQueueHalfEmpty:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack.pop()

    def empty(self):
        return not self.in_stack

q = MyQueueHalfEmpty()
q.push(1)
q.push(2)
print(q.pop(), q.empty())
```

<!-- output -->
```text
1 True
```
<!-- /output -->

2 被倒到 `out_stack` 裡了，`in_stack` 是空的，就以為整個 queue 都空了。兩個 stack 都空才是空的。

</details>

**錯誤 3：`peek` 沒有先倒**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
class MyQueuePeekNoMove:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def peek(self):
        return self.out_stack[-1]

q = MyQueuePeekNoMove()
q.push(1)
print(q.peek())
```

<!-- output -->
```text
IndexError: list index out of range
```
<!-- /output -->

東西都還在 `in_stack`，`out_stack` 是空的。`peek` 和 `pop` 一樣要先倒。

</details>

### 7. 追問與變化題

**追問 1：反過來，用 queue 做 stack？**（LeetCode 225）

<details>
<summary>答案</summary>

只用一個 queue：每次 push 之後，把新元素前面的全部從前面拿出來、放回後面，新元素就到了最前面。push 是 O(n)，pop 是 O(1)。

```python
from collections import deque

class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x):
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self):
        return self.q.popleft()

    def top(self):
        return self.q[0]

    def empty(self):
        return not self.q

s = MyStack()
for x in (1, 2, 3):
    s.push(x)
print(s.q)
print(s.top(), s.pop(), s.pop(), s.empty())
```

<!-- output -->
```text
deque([3, 2, 1])
3 3 2 False
```
<!-- /output -->

</details>

**追問 2：「攤銷 O(1)」和「每次都 O(1)」差在哪？**

<details>
<summary>答案</summary>

攤銷是「很多次加起來再平均」：某一次 pop 可能要倒 n 個，那一次是 O(n)，但它把之後 n 次 pop 要用的都準備好了。如果系統要求**每一次**都要快（例如即時系統），這個寫法會偶爾慢一下；一般情況看平均就夠了。Python list 的 `append` 也是攤銷 O(1)：空間不夠時要整個搬到更大的地方，但不常發生。

</details>

---

## 10.5 後綴運算式求值【常考】

<!-- solution: ch10_05_eval_rpn -->

> 練習：[`practice/ch10_05_eval_rpn.py`](practice/ch10_05_eval_rpn.py) · 自我檢查：`python3 scripts/check.py ch10_05`

### 1. 題目

`tokens` 是一個**後綴運算式**（逆波蘭表示法：運算子寫在它的兩個數字**後面**），算出結果。運算子只有 `+ - * /`，數字可能是負的；除法要**往 0 的方向捨去**。運算式一定合法，也不會除以 0。（LeetCode 150）

| 輸入 | 一般的寫法 | 輸出 |
|---|---|---|
| `["2", "1", "+", "3", "*"]` | `(2 + 1) * 3` | `9` |
| `["4", "13", "5", "/", "+"]` | `4 + 13 / 5` | `6` |
| `["6", "-4", "/"]` | `6 / -4` | `-1` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- `tokens` 裡都是**字串**，數字要 `int()` 轉過才能算。
- `"-11"` 是一個負數，不是減號；判斷運算子要整個字串比對。
- 除法往 0 捨去：`6 / -4` 是 `-1`，不是 Python `//` 算出來的 `-2`。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 除法怎麼捨去？ | Python 的 `//` 往負無窮捨去，負數時和往 0 捨去不同 | 往 0 捨去 |
| 數字可能是負的嗎？ | 負數字串的開頭是 `-`，不能用 `isdigit` 判斷 | 可能 |
| 運算式一定合法嗎？ | 不合法的話，pop 時 stack 可能是空的 | 一定合法 |

</details>

### 3. 規律與做法

- 從左到右讀：數字就 push；遇到運算子就 pop 兩個數字出來算，結果 push 回去。全部讀完，stack 裡剩下的那一個就是答案。
- **先 pop 出來的是右邊的數字**：`["4", "2", "-"]` 是 `4 - 2`，先 pop 出來的是 2，所以 `b = pop()`、`a = pop()`，算 `a - b`。
- 往 0 捨去用 `int(a / b)`：`/` 先算出小數，`int()` 直接砍掉小數部分。

```python
stack = []
for t in ["2", "1", "+", "3", "*"]:
    if t == "+":
        b, a = stack.pop(), stack.pop()
        stack.append(a + b)
    elif t == "*":
        b, a = stack.pop(), stack.pop()
        stack.append(a * b)
    else:
        stack.append(int(t))
    print(f"讀到 {t}：stack = {stack}")
```

<!-- output -->
```text
讀到 2：stack = [2]
讀到 1：stack = [2, 1]
讀到 +：stack = [3]
讀到 3：stack = [3, 3]
讀到 *：stack = [9]
```
<!-- /output -->

```python
print(6 / -4, int(6 / -4), 6 // -4)
print(13 / 5, int(13 / 5), 13 // 5)
```

<!-- output -->
```text
-1.5 -1 -2
2.6 2 2
```
<!-- /output -->

### 4. 程式

**解法一：stack + if**（面試的主解）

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

**解法二：運算子查 dict**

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

`lambda a, b: a + b` 是沒有名字的小函式。要多支援一種運算子時，只要在 dict 多加一行。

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| stack + if | O(n) | O(n) |
| 運算子查 dict | O(n) | O(n) |

**一句話怎麼講**：「每個 token 只處理一次，push、pop 都是 O(1)，時間 O(n)；stack 最多放大約一半的 token，空間 O(n)。」

### 6. 常見錯誤

**錯誤 1：除法用 `//`**

<details>
<summary>程式和執行結果</summary>

```python
def eval_floor_div(tokens):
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
                stack.append(a // b)
        else:
            stack.append(int(t))
    return stack.pop()

print(eval_floor_div(["13", "5", "/"]), eval_rpn(["13", "5", "/"]))
print(eval_floor_div(["6", "-4", "/"]), eval_rpn(["6", "-4", "/"]))
```

<!-- output -->
```text
2 2
-2 -1
```
<!-- /output -->

正數時一樣；結果是負數時，`//` 往負無窮捨去（-1.5 變 -2），題目要往 0 捨去（-1.5 變 -1）。只拿正數的例子測，抓不到這個 bug。

</details>

**錯誤 2：兩個數字的順序拿反**

<details>
<summary>程式和執行結果</summary>

```python
def eval_swapped(tokens):
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            a = stack.pop()
            b = stack.pop()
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

print(eval_swapped(["4", "2", "-"]), eval_rpn(["4", "2", "-"]))
print(eval_swapped(["8", "2", "/"]), eval_rpn(["8", "2", "/"]))
print(eval_swapped(["2", "1", "+", "3", "*"]))
```

<!-- output -->
```text
-2 2
0 4
9
```
<!-- /output -->

先 pop 出來的是右邊的數字，這裡卻把它當成左邊。加法、乘法順序不影響，所以最後一個例子還是 9；減法、除法就錯了。測試一定要有減法和除法。

</details>

**錯誤 3：用 `isdigit()` 判斷是不是數字**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def eval_isdigit(tokens):
    stack = []
    for t in tokens:
        if t.isdigit():
            stack.append(int(t))
        else:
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
    return stack.pop()

print(eval_isdigit(["2", "1", "+"]), "-3".isdigit())
print(eval_isdigit(["2", "-3", "*"]))
```

<!-- output -->
```text
3 False
IndexError: pop from empty list
```
<!-- /output -->

`"-3".isdigit()` 是 False，負數被當成運算子，stack 裡只有一個 2 就要 pop 兩次。判斷要反過來：是不是那四個運算子，不是的話就是數字。

</details>

### 7. 追問與變化題

**追問 1：一般的寫法（中序，例如 `( 2 + 1 ) * 3`）怎麼算？**

<details>
<summary>答案</summary>

先轉成後綴，再用這題的程式算。轉換也用 stack（調度場演算法）：數字直接輸出；運算子放進 stack 之前，先把 stack 裡優先順序**大於或等於**它的運算子拿出來輸出；遇到右括號，就一直輸出到左括號為止。

```python
def to_postfix(tokens):
    prec = {"+": 1, "-": 1, "*": 2, "/": 2}
    out = []
    ops = []
    for t in tokens:
        if t in prec:
            while ops and ops[-1] != "(" and prec[ops[-1]] >= prec[t]:
                out.append(ops.pop())
            ops.append(t)
        elif t == "(":
            ops.append(t)
        elif t == ")":
            while ops[-1] != "(":
                out.append(ops.pop())
            ops.pop()
        else:
            out.append(t)
    while ops:
        out.append(ops.pop())
    return out

for expr in ("( 2 + 1 ) * 3", "2 + 3 * 4", "10 - 4 - 3"):
    postfix = to_postfix(expr.split())
    print(expr, "→", " ".join(postfix), "=", eval_rpn(postfix))
```

<!-- output -->
```text
( 2 + 1 ) * 3 → 2 1 + 3 * = 9
2 + 3 * 4 → 2 3 4 * + = 14
10 - 4 - 3 → 10 4 - 3 - = 3
```
<!-- /output -->

「大於或等於」的等於，讓同一級的運算從左算到右：`10 - 4 - 3` 是 `(10 - 4) - 3`，不是 `10 - (4 - 3)`。

</details>

**追問 2：數字很大時，`int(a / b)` 還準嗎？**

<details>
<summary>答案</summary>

不一定。`/` 會先變成浮點數，浮點數只有大約 15、16 位有效數字，太大的整數會失真。要完全準確就只用整數運算：先用絕對值做 `//`，兩個數字異號時再加上負號。

```python
a, b = 10**17 + 1, 1
print(int(a / b), a // b)

def div_toward_zero(a, b):
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q

print(div_toward_zero(10**17 + 1, 1), div_toward_zero(6, -4), div_toward_zero(-7, 2))
```

<!-- output -->
```text
100000000000000000 100000000000000001
100000000000000001 -1 -3
```
<!-- /output -->

LeetCode 這題的數字都在 32 位元整數的範圍內，`int(a / b)` 就夠用；面試時能講出這個限制是加分。

</details>
