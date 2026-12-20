# 第 9 章 Linked list【常考】

> **一句話重點**：linked list 的題目都在做幾件固定的事：另外用一個指標從頭走到 `None`；改 `.next` 之前先把下一個存起來；要刪節點就站在**前一個**節點；頭可能被刪掉或換掉時，在前面接一個 **dummy 節點**；找中間、倒數第 n 個、有沒有環，用**快慢指標**。先在白板上畫 `1 → 2 → 3 → None`，照著圖改箭頭，比背程式可靠。

這章每一題開口前幾乎都要問同一組問題：

| 問什麼 | 為什麼 |
|---|---|
| 節點的定義會給我嗎？ | 通常會給（LeetCode 也是）；沒給就自己寫 [9.1](#91-建立和走訪-linked-list常考) 的 `ListNode`，只要 `val` 和 `next` |
| 空的 list 怎麼表示？ | 通常是 `head = None`；每一題都要先想 `None` 進來會不會在 `.next` 出錯 |
| 可以直接改原本的節點，還是要建一條新的？ | 決定能不能原地改箭頭 |
| 單向還是雙向？ | 雙向的每個節點還有 `prev` 要一起改 |

講義裡的程式區塊都可以直接用 9.1 的 `ListNode` 和 `build_list`；`print` 一個節點，會印出從它開始的整條 list（例如 `1 → 2 → 3`）。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 9.1 | [建立和走訪 linked list](#91-建立和走訪-linked-list常考) | 【常考】 | 另外用 `node` 走，`while node:` 走到 `None`；建立時用 dummy 當假的頭，`tail` 一路接在尾巴 |
| 9.2 | [刪除指定值的節點](#92-刪除指定值的節點常考) | 【常考】 | 站在**前一個**節點刪：`curr.next = curr.next.next`；頭也可能被刪，所以接一個 dummy |
| 9.3 | [刪除排序 linked list 裡的重複值](#93-刪除排序-linked-list-裡的重複值常考) | 【常考】 | 排好序時重複的一定相鄰；跟下一個一樣就跳過下一個，刪完**不要**往前走 |
| 9.4 | [反轉 linked list](#94-反轉-linked-list常考) | 【常考】 | `prev`、`curr`、`nxt` 三個指標：先存 `curr.next`，再讓 `curr.next = prev`，兩個指標一起往前；最後 `prev` 是新的頭 |
| 9.5 | [合併兩條排序好的 linked list](#95-合併兩條排序好的-linked-list常考) | 【常考】 | dummy + `tail`，每次接比較小的節點；一邊接完，另一邊剩下的整段接上 |
| 9.6 | [找中間節點](#96-找中間節點常考) | 【常考】 | 快慢指標：`fast` 一次兩步、`slow` 一次一步，`fast` 走到底時 `slow` 在中間 |
| 9.7 | [判斷 linked list 有沒有環](#97-判斷-linked-list-有沒有環常考) | 【常考】 | 快慢指標：有環的話 `fast` 會從後面追上 `slow`；沒環的話 `fast` 會先走到 `None` |
| 9.8 | [刪除倒數第 n 個節點](#98-刪除倒數第-n-個節點加分) | 【加分】 | dummy + `fast` 先走 n 步，再一起走；`fast` 停在最後一個時，`slow` 停在要刪的前一個 |

---

## 9.1 建立和走訪 linked list【常考】

<!-- solution: ch09_01_linked_list_basics -->

> 練習：[`practice/ch09_01_linked_list_basics.py`](practice/ch09_01_linked_list_basics.py) · 自我檢查：`python3 scripts/check.py ch09_01`

### 1. 題目

寫三個函式：

| 函式 | 做什麼 | 例子 |
|---|---|---|
| `build_list(values)` | 用 Python list 建出 linked list，回傳頭節點 | `[1, 2, 3]` → `1 → 2 → 3`；`[]` → `None` |
| `to_list(head)` | 把 linked list 轉回 Python list | `1 → 2 → 3` → `[1, 2, 3]` |
| `list_length(head)` | 回傳有幾個節點 | `1 → 2 → 3` → `3`；`None` → `0` |

節點的定義（LeetCode 也是這樣給）。`__repr__` 只是為了 `print` 時看得到整條 list，面試時不用寫：

```python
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
```

一個節點只知道自己的值 `val` 和下一個節點 `next`，最後一個節點的 `next` 是 `None`。手上只有頭節點 `head`，要找其他節點只能從頭一個一個走：

```python
head = ListNode(1, ListNode(2, ListNode(3)))
print(head)
print(head.val, head.next.val, head.next.next.val, head.next.next.next)
```

<!-- output -->
```text
1 → 2 → 3
1 2 3 None
```
<!-- /output -->

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- `build_list` 回傳的是**頭節點**，不是最後一個節點，也不是 Python list。
- 空的 Python list 要回傳 `None`，不是一個值是 0 的節點。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 節點的定義會給我嗎？ | 沒給就要自己寫 `ListNode` | 自己寫，只要 `val` 和 `next` |
| 空的 list 怎麼表示？ | 決定 `build_list([])` 回傳什麼、長度從哪裡開始算 | `None` |
| 寫成函式還是 class？ | 有的面試官會要你寫一個 `LinkedList` class（見追問 1） | 函式，傳進來、傳回去的都是頭節點 |

</details>

### 3. 規律與做法

- **走訪**：另外用一個變數 `node` 從 `head` 開始，`while node:` 一直做 `node = node.next`，走到 `None` 就停。`head` 本身不要動，不然就找不到頭了。
- **`while node:` 和 `while node.next:` 不一樣**：前者每個節點都會處理到；後者會停在最後一個節點上（要在尾巴接東西時才用），而且 `node` 是 `None` 時直接出錯。
- **建立**：`tail` 永遠指著目前最後一個節點，每來一個值就 `tail.next = ListNode(v)`、`tail = tail.next`。
- **dummy 節點**：一開始一個節點都沒有，`tail` 沒東西可以指，所以第一個節點要特別處理。先放一個假的節點 `dummy` 當起點，第一個節點就跟其他節點一樣接在 `tail` 後面，最後回傳 `dummy.next`。這招在 9.2、9.5、9.8 都會再用到。

```text
dummy → 1 → 2 → 3 → None
        ↑       ↑
   dummy.next  tail
```

### 4. 程式

**最直覺：第一個節點特別處理**

```python
def build_list_no_dummy(values):
    if not values:
        return None
    head = ListNode(values[0])
    tail = head
    for v in values[1:]:
        tail.next = ListNode(v)
        tail = tail.next
    return head
```

**解法：dummy 節點**（面試的主解）

```python
def build_list(values):
    dummy = ListNode(0)
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next
```

dummy 的值是多少不重要，它不會出現在答案裡。`values` 是空的時候迴圈不會跑，`dummy.next` 還是 `None`，空的情況不用另外寫。

**走訪：轉回 Python list**

```python
def to_list(head):
    vals = []
    node = head
    while node:
        vals.append(node.val)
        node = node.next
    return vals
```

**算長度，解法一：迴圈**

```python
def list_length(head):
    count = 0
    node = head
    while node:
        count += 1
        node = node.next
    return count
```

**算長度，解法二：遞迴**

```python
def list_length_recursive(head):
    if head is None:
        return 0
    return 1 + list_length_recursive(head.next)
```

<!-- gen: calls(list_length_recursive(build_list([1, 2, 3]))) -->

```text
list_length_recursive(1 → 2 → 3) → 3
└── list_length_recursive(2 → 3) → 2
    └── list_length_recursive(3) → 1
        └── list_length_recursive(None) → 0

共呼叫 4 次
```

<!-- /gen -->

```python
head = build_list([1, 2, 3])
print(head)
print(build_list_no_dummy([1, 2, 3]))
print(to_list(head), list_length(head), list_length_recursive(head))
print(build_list([]), to_list(None), list_length(None))
```

<!-- output -->
```text
1 → 2 → 3
1 → 2 → 3
[1, 2, 3] 3 3
None [] 0
```
<!-- /output -->

### 5. 複雜度

| 函式 | 時間 | 空間 |
|---|---|---|
| `build_list`（兩種） | O(n) | O(n)（n 個新節點） |
| `to_list` | O(n) | O(n)（結果的 list） |
| `list_length` 迴圈 | O(n) | O(1) |
| `list_length_recursive` | O(n) | O(n)（遞迴深度 n） |

**一句話怎麼講**：「linked list 沒辦法直接跳到第 k 個，每個操作都要從頭走一次，所以是 O(n)；迴圈算長度只用一個計數器，空間 O(1)，遞迴版要多 O(n) 的呼叫堆疊。」

### 6. 常見錯誤

**錯誤 1：直接拿 `head` 往前走**

<details>
<summary>程式和執行結果</summary>

```python
def build_move_head(values):
    head = ListNode(values[0])
    for v in values[1:]:
        head.next = ListNode(v)
        head = head.next
    return head

print(build_move_head([1, 2, 3]))
```

<!-- output -->
```text
3
```
<!-- /output -->

`head` 一路被移到最後一個節點，回傳的是尾巴，前面的 1、2 再也找不回來。要另外用一個 `tail` 往前走，`head` 留著不動。

</details>

**錯誤 2：走訪寫成 `while node.next:`**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def length_check_next(head):
    count = 0
    node = head
    while node.next:
        count += 1
        node = node.next
    return count

print(length_check_next(build_list([1, 2, 3])))
print(length_check_next(None))
```

<!-- output -->
```text
2
AttributeError: 'NoneType' object has no attribute 'next'
```
<!-- /output -->

走到最後一個節點時 `node.next` 是 `None`，迴圈就結束了，最後一個節點沒算到，少 1；空的 list 時 `node` 本身就是 `None`，`None.next` 直接出錯。

</details>

**錯誤 3：每次放在最前面，順序反了**

<details>
<summary>程式和執行結果</summary>

```python
def build_prepend(values):
    head = None
    for v in values:
        head = ListNode(v, head)
    return head

print(build_prepend([1, 2, 3]))
```

<!-- output -->
```text
3 → 2 → 1
```
<!-- /output -->

`ListNode(v, head)` 是把新節點放在**最前面**，照 1、2、3 的順序放，最後的頭是 3。要用這種寫法就要倒著放：`for v in reversed(values)`。9.4 的 `reverse_list_copy` 就是利用這個特性來反轉。

</details>

### 7. 追問與變化題

**追問 1：要你寫成一個 `LinkedList` class，有 `append` 和 `prepend`？**

<details>
<summary>答案</summary>

多存一個 `tail`，接在尾巴才是 O(1)；沒有 `tail` 的話，每次 `append` 都要從頭走到尾，是 O(n)。

```python
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, val):
        node = ListNode(val)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def prepend(self, val):
        self.head = ListNode(val, self.head)
        if self.tail is None:
            self.tail = self.head
        self.size += 1

ll = LinkedList()
ll.append(2)
ll.append(3)
ll.prepend(1)
print(ll.head, ll.size)
```

<!-- output -->
```text
1 → 2 → 3 3
```
<!-- /output -->

空的時候 `head` 和 `tail` 都是 `None`，第一個節點要同時設成 `head` 和 `tail`。

</details>

**追問 2：linked list 和 Python 的 list 差在哪？**

<details>
<summary>答案</summary>

Python 的 list 底層是一塊連續的陣列，可以直接用位置算出第 k 個在哪；linked list 只能從頭一個一個走。

| 操作 | Python list | linked list |
|---|---|---|
| 拿第 k 個 | O(1)，`nums[k]` | O(k)，從頭走 k 步 |
| 在最前面插入或刪除 | O(n)，後面全部要搬 | O(1)，改 `head` 就好 |
| 在中間插入或刪除 | O(n)，後面全部要搬 | 手上已經有前一個節點的話 O(1)，改一個箭頭 |
| 在尾巴加 | 平均 O(1)，`append` | 有存 `tail` 才是 O(1) |

平常寫 Python 幾乎都用 list；面試考 linked list，主要是看你會不會操作指標、會不會處理 `None`。

</details>

---

## 9.2 刪除指定值的節點【常考】

<!-- solution: ch09_02_remove_value -->

> 練習：[`practice/ch09_02_remove_value.py`](practice/ch09_02_remove_value.py) · 自我檢查：`python3 scripts/check.py ch09_02`

### 1. 題目

給一條 linked list 的頭節點 `head` 和一個值 `val`，刪掉**所有**值等於 `val` 的節點，回傳新的頭節點。（LeetCode 203）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 6 → 3 → 6`，`val = 6` | `1 → 2 → 3` |
| `6 → 6 → 1`，`val = 6` | `1` |
| `7 → 7`，`val = 7` | `None` |
| `None`，`val = 1` | `None` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 要刪的是**所有**等於 `val` 的節點，不是只刪第一個。
- 頭也可能被刪掉，甚至全部被刪光，所以回傳的頭不一定是原本的 `head`。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 刪全部，還是只刪第一個？ | 只刪第一個的話，刪完就可以停（見追問 1） | 全部 |
| 頭被刪掉、全部刪光要回傳什麼？ | 回傳的頭會變 | 回傳新的頭；全部刪光回傳 `None` |
| 可以直接改原本的 list 嗎？ | 決定是改箭頭還是建新的 | 可以 |

</details>

### 3. 規律與做法

- 單向 linked list 只能往後看。要刪一個節點，得站在它的**前一個**節點，讓前一個直接跳過它：`curr.next = curr.next.next`。
- 所以迴圈每次看的是 `curr.next`（下一個要不要刪），不是 `curr` 自己。
- 刪掉之後 `curr` **不要往前走**：新的 `curr.next` 還沒檢查過，可能也要刪（`6 → 6` 連續兩個）。沒刪才往前走。
- 頭沒有前一個節點，所以頭要另外處理：`remove_value_no_dummy` 先用一個 `while` 把開頭要刪的跳過。在頭前面接一個 **dummy 節點**，頭就有「前一個」了，跟其他節點一樣處理，最後回傳 `dummy.next`。

```text
刪之前：2 → 6 → 3    curr 在 2，curr.next 是 6
刪之後：2 → 3        curr.next = curr.next.next，6 沒有節點指到它了
```

### 4. 程式

**最直覺：先跳過開頭要刪的節點**

```python
def remove_value_no_dummy(head, val):
    while head and head.val == val:
        head = head.next
    curr = head
    while curr and curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head
```

**解法：dummy 節點**（面試的主解）

```python
def remove_value(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next
```

`ListNode(0, head)` 是一個 `next` 指向 `head` 的假節點。`curr` 從 dummy 開始，所以永遠不會是 `None`，迴圈條件只要檢查 `curr.next`。

```python
print(remove_value(build_list([1, 2, 6, 3, 6]), 6))
print(remove_value(build_list([6, 6, 1]), 6))
print(remove_value_no_dummy(build_list([6, 6, 1]), 6))
print(remove_value(build_list([7, 7]), 7), remove_value(None, 1))
```

<!-- output -->
```text
1 → 2 → 3
1
1
None None
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 先跳過開頭 | O(n) | O(1) |
| dummy 節點 | O(n) | O(1) |

**一句話怎麼講**：「每個節點只看一次，時間 O(n)；只多了一個 dummy 和一個指標，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：沒處理頭**

<details>
<summary>程式和執行結果</summary>

```python
def remove_skip_head(head, val):
    curr = head
    while curr and curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head

print(remove_skip_head(build_list([6, 1, 6]), 6))
```

<!-- output -->
```text
6 → 1
```
<!-- /output -->

迴圈只檢查 `curr.next`，頭從來沒被檢查過，第一個 6 留了下來。

</details>

**錯誤 2：刪完也往前走**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def remove_always_move(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        curr = curr.next
    return dummy.next

print(remove_always_move(build_list([1, 6, 6, 2]), 6))
print(remove_always_move(build_list([1, 6]), 6))
```

<!-- output -->
```text
1 → 6 → 2
AttributeError: 'NoneType' object has no attribute 'next'
```
<!-- /output -->

刪掉第一個 6 之後，`curr` 直接走到第二個 6 **上面**，第二個 6 變成「自己」而不是「下一個」，就沒被檢查到。刪的是最後一個節點時更糟：`curr` 走到 `None`，下一圈的 `curr.next` 直接出錯。

</details>

**錯誤 3：回傳 `head` 而不是 `dummy.next`**

<details>
<summary>程式和執行結果</summary>

```python
def remove_return_head(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head

print(remove_return_head(build_list([6, 1, 2]), 6))
```

<!-- output -->
```text
6 → 1 → 2
```
<!-- /output -->

頭被刪掉時，改的是 `dummy.next`；原本的頭節點 6 自己沒被改，`next` 還指著 1，從它開始印，6 就還在。

</details>

### 7. 追問與變化題

**追問 1：只刪第一個等於 `val` 的節點？**

<details>
<summary>答案</summary>

刪完就 `break`：

```python
def remove_first(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
            break
        curr = curr.next
    return dummy.next

print(remove_first(build_list([1, 6, 2, 6]), 6))
```

<!-- output -->
```text
1 → 2 → 6
```
<!-- /output -->

</details>

**追問 2：只給你要刪的那個節點，沒有給 `head`？**（LeetCode 237）

<details>
<summary>答案</summary>

拿不到前一個節點，就把**下一個節點的值抄過來**，再刪掉下一個。前提是要刪的不是最後一個節點（題目會保證）。

```python
def delete_node(node):
    node.val = node.next.val
    node.next = node.next.next

head = build_list([4, 5, 1, 9])
delete_node(head.next)
print(head)
```

<!-- output -->
```text
4 → 1 → 9
```
<!-- /output -->

被刪掉的其實是原本放 1 的那個節點，只是 5 那個節點的值被改成了 1，看起來就像 5 被刪掉。

</details>

---

## 9.3 刪除排序 linked list 裡的重複值【常考】

<!-- solution: ch09_03_remove_duplicates -->

> 練習：[`practice/ch09_03_remove_duplicates.py`](practice/ch09_03_remove_duplicates.py) · 自我檢查：`python3 scripts/check.py ch09_03`

### 1. 題目

給一條已經**由小到大排好**的 linked list，刪掉重複的值，讓每個值只留一個，回傳頭節點。（LeetCode 83）

| 輸入 | 輸出 |
|---|---|
| `1 → 1 → 2` | `1 → 2` |
| `1 → 1 → 2 → 3 → 3` | `1 → 2 → 3` |
| `2 → 2 → 2` | `2` |
| `None` | `None` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 重複的值要**留一個**，不是全部刪掉（全部刪掉是另一題，見追問 1）。
- 「排好序」是關鍵條件：重複的值一定排在一起。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 一定有排序嗎？ | 有排序才能只比相鄰的；沒排序要用 set 記住看過的 | 有排序 |
| 重複的要留一個，還是全部刪掉？ | 兩種寫法不同 | 留一個 |
| 可以用額外的空間嗎？ | 不行的話不能用 set | 可以，但主解只用 O(1) |

</details>

### 3. 規律與做法

- **最直覺**：用 set 記住看過的值，遇到看過的就刪掉（讓 `prev.next` 跳過它）。有沒有排序都能用，但要 O(n) 的空間。
- **用上「排好序」**：重複的值一定相鄰，所以只要比 `curr` 和 `curr.next`：一樣就跳過下一個（`curr.next = curr.next.next`），不一樣才往前走。
- 跟 9.2 一樣，刪掉之後 `curr` 不動，因為新的下一個可能還是同一個值（`2 → 2 → 2`）。
- 每個值第一次出現的節點都會留下來，頭一定不會被刪，所以這題不需要 dummy。

### 4. 程式

**最直覺：用 set 記住看過的值**

```python
def remove_duplicates_seen(head):
    seen = set()
    prev = None
    curr = head
    while curr:
        if curr.val in seen:
            prev.next = curr.next
        else:
            seen.add(curr.val)
            prev = curr
        curr = curr.next
    return head
```

`prev` 是上一個**留下來**的節點。第一個節點一定沒看過，所以 `prev` 還是 `None` 的時候，不會走到 `prev.next = ...` 那一行。

**解法：只比相鄰的**（面試的主解）

```python
def remove_duplicates(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head
```

```python
print(remove_duplicates(build_list([1, 1, 2])))
print(remove_duplicates(build_list([1, 1, 2, 3, 3])))
print(remove_duplicates(build_list([2, 2, 2])))
print(remove_duplicates(None))
print(remove_duplicates_seen(build_list([1, 1, 2, 3, 3])))
```

<!-- output -->
```text
1 → 2
1 → 2 → 3
2
None
1 → 2 → 3
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| set 記住看過的值 | O(n) | O(n) |
| 只比相鄰的 | O(n) | O(1) |

**一句話怎麼講**：「每個節點只看一次，時間 O(n)；因為排好序，只要跟下一個比，不用 set，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：刪完也往前走**

<details>
<summary>程式和執行結果</summary>

```python
def remove_dup_always_move(head):
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        curr = curr.next
    return head

print(remove_dup_always_move(build_list([1, 1, 1, 2])))
```

<!-- output -->
```text
1 → 1 → 2
```
<!-- /output -->

三個 1 連在一起時，刪掉第二個 1 之後 `curr` 直接走到第三個 1 上，第一個和第三個 1 沒有比到。

</details>

**錯誤 2：沒排序也只比相鄰的**

<details>
<summary>程式和執行結果</summary>

```python
print(remove_duplicates(build_list([1, 2, 1, 2])))
print(remove_duplicates_seen(build_list([1, 2, 1, 2])))
```

<!-- output -->
```text
1 → 2 → 1 → 2
1 → 2
```
<!-- /output -->

只比相鄰的寫法靠的是「重複的值排在一起」。沒排序時兩個 1 不相鄰，一個都刪不掉；要用 set 的版本。所以開口先問有沒有排序。

</details>

**錯誤 3：沒擋空的 list**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def remove_dup_no_empty_check(head):
    curr = head
    while curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return head

print(remove_dup_no_empty_check(build_list([1, 1, 2])))
print(remove_dup_no_empty_check(None))
```

<!-- output -->
```text
1 → 2
AttributeError: 'NoneType' object has no attribute 'next'
```
<!-- /output -->

一般的例子都對，只有 `head` 是 `None` 時，第一次檢查 `curr.next` 就出錯。寫完一定要拿空的 list 走一次。

</details>

### 7. 追問與變化題

**追問 1：重複的值一個都不留？**（LeetCode 82）

<details>
<summary>答案</summary>

`1 → 2 → 3 → 3 → 4 → 4 → 5` 變成 `1 → 2 → 5`。頭也可能被刪掉，所以要 dummy；`prev` 停在最後一個確定留下來的節點，遇到一段重複的就整段跳過：

```python
def remove_all_duplicates(head):
    dummy = ListNode(0, head)
    prev = dummy
    curr = head
    while curr:
        if curr.next and curr.val == curr.next.val:
            dup = curr.val
            while curr and curr.val == dup:
                curr = curr.next
            prev.next = curr
        else:
            prev = curr
            curr = curr.next
    return dummy.next

print(remove_all_duplicates(build_list([1, 2, 3, 3, 4, 4, 5])))
print(remove_all_duplicates(build_list([1, 1, 1, 2, 3])))
print(remove_all_duplicates(build_list([1, 1])))
```

<!-- output -->
```text
1 → 2 → 5
2 → 3
None
```
<!-- /output -->

</details>

**追問 2：沒排序，又不能用額外的空間？**

<details>
<summary>答案</summary>

每個節點往後掃一次，把後面跟它一樣的值都刪掉，時間變成 O(n²)：

```python
def remove_duplicates_unsorted(head):
    curr = head
    while curr:
        runner = curr
        while runner.next:
            if runner.next.val == curr.val:
                runner.next = runner.next.next
            else:
                runner = runner.next
        curr = curr.next
    return head

print(remove_duplicates_unsorted(build_list([3, 1, 3, 2, 1])))
```

<!-- output -->
```text
3 → 1 → 2
```
<!-- /output -->

用 set 是 O(n) 時間、O(n) 空間；這個是 O(n²) 時間、O(1) 空間。用空間換時間，是面試常被問的取捨。

</details>

---

## 9.4 反轉 linked list【常考】

<!-- solution: ch09_04_reverse_linked_list -->

> 練習：[`practice/ch09_04_reverse_linked_list.py`](practice/ch09_04_reverse_linked_list.py) · 自我檢查：`python3 scripts/check.py ch09_04`

### 1. 題目

給一條 singly linked list 的頭節點 `head`，把整條 list 反轉，回傳新的頭節點。

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3` | `3 → 2 → 1` |
| `None`（空的 list） | `None` |
| `7`（只有一個節點） | `7` |

節點的定義和 `build_list` 見 [9.1](#91-建立和走訪-linked-list常考)。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 要回傳的是**新的頭**（原本的尾巴），不是原本的 `head`。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 單向還是雙向？ | 雙向的每個節點還有 `prev` 要改 | 單向 |
| 可以直接改原本的節點，還是要建一條新的？ | 決定能不能原地反轉 | 可以原地改 |
| 空的 list 怎麼表示？ | `head` 是 `None` 時不能去拿 `.next` | `None`，回傳 `None` |

</details>

### 3. 規律與做法

每一步固定四個動作，**順序不能換**：

| 順序 | 程式 | 白話 |
|---|---|---|
| 1 | `nxt = curr.next` | 先記住下一個，不然箭頭一改就找不到後面了 |
| 2 | `curr.next = prev` | 箭頭轉向，指回前一個 |
| 3 | `prev = curr` | 「已反轉好」的部分多了 `curr` |
| 4 | `curr = nxt` | 往下一個走 |

- **最直覺的做法**：把值全部倒進 Python list，再倒著建一條新的 linked list。好懂，但要 O(n) 額外空間，而且建了新節點；如果面試官要求原地反轉就不行。
- **遞迴的想法**：先把 `head` 後面那段反轉好，這時 `head.next` 變成那段的尾巴，再讓它指回 `head`（`head.next.next = head`），最後把 `head.next` 設成 `None`。

### 4. 程式

**最直覺：倒進 list 再重建**

```python
def reverse_list_copy(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    new_head = None
    for v in vals:
        new_head = ListNode(v, new_head)
    return new_head
```

每次把新節點放在最前面，照 1、2、3 的順序放，最後就是 3 → 2 → 1。

**解法一：迴圈，原地把箭頭轉向**（面試的主解）

```python
def reverse_list_iterative(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev
```

**解法二：遞迴**

```python
def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

呼叫樹（參數是呼叫當下的樣子，回傳值是最後的樣子）。每一層回傳的都是同一個節點 3，也就是新的頭：

<!-- gen: calls(reverse_list_recursive(build_list([1, 2, 3]))) -->

```text
reverse_list_recursive(1 → 2 → 3) → 3 → 2 → 1
└── reverse_list_recursive(2 → 3) → 3 → 2 → 1
    └── reverse_list_recursive(3) → 3 → 2 → 1

共呼叫 3 次
```

<!-- /gen -->

```python
print(reverse_list_copy(build_list([1, 2, 3])))
print(reverse_list_iterative(build_list([1, 2, 3])))
print(reverse_list_recursive(build_list([1, 2, 3])))
print(reverse_list_iterative(None), reverse_list_iterative(ListNode(7)))
```

<!-- output -->
```text
3 → 2 → 1
3 → 2 → 1
3 → 2 → 1
None 7
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 倒進 list 再重建 | O(n) | O(n)（list 和新節點） |
| 迴圈 | O(n) | O(1)（只有三個指標） |
| 遞迴 | O(n) | O(n)（遞迴深度 n） |

**一句話怎麼講**：「每個節點只處理一次，時間 O(n)；迴圈版只用三個指標，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：沒先存下一個就改箭頭**

<details>
<summary>程式和執行結果</summary>

```python
def reverse_lost_next(head):
    prev = None
    curr = head
    while curr:
        curr.next = prev
        prev = curr
        curr = curr.next
    return prev

print(reverse_lost_next(build_list([1, 2, 3])))
```

<!-- output -->
```text
1
```
<!-- /output -->

`curr.next = prev` 之後，`curr.next` 已經是 `None`，後面的 2、3 找不回來，迴圈只跑一圈。

</details>

**錯誤 2：回傳 `curr` 而不是 `prev`**

<details>
<summary>程式和執行結果</summary>

```python
def reverse_return_curr(head):
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return curr

print(reverse_return_curr(build_list([1, 2, 3])))
```

<!-- output -->
```text
None
```
<!-- /output -->

迴圈結束的條件就是 `curr` 變成 `None`，所以它一定是 `None`。

</details>

**錯誤 3：遞迴版忘了 `head.next = None`**

<details>
<summary>程式和執行結果</summary>

```python
def reverse_keep_old_next(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_keep_old_next(head.next)
    head.next.next = head
    return new_head

node = reverse_keep_old_next(build_list([1, 2, 3]))
for _ in range(7):
    print(node.val, end=" ")
    node = node.next
print()
```

<!-- output -->
```text
3 2 1 2 1 2 1
```
<!-- /output -->

原本的頭（節點 1）還指著 2，2 又指回 1，變成一個環，整條 list 走不完（這裡只走 7 步就停）。直接 `print` 這條 list 會停不下來。

</details>

### 7. 追問與變化題

**追問 1：list 很長時遞迴版會怎樣？**

<details>
<summary>答案</summary>

遞迴深度是 n，超過 Python 的遞迴深度上限（預設 1000）就會報錯：

<!-- verify: error RecursionError -->

```python
head = build_list(range(1, 5001))
print(reverse_list_recursive(head))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

迴圈版沒有這個問題：

```python
head = build_list(range(1, 5001))
new_head = reverse_list_iterative(head)
print(new_head.val, new_head.next.val)
```

<!-- output -->
```text
5000 4999
```
<!-- /output -->

</details>

**追問 2：雙向 linked list 怎麼反轉？**

<details>
<summary>答案</summary>

雙向的節點多了 `prev`。每個節點把自己的 `prev` 和 `next` 對調就好；對調之後，原本的下一個變成在 `prev` 裡，所以往前走要用 `curr.prev`。

```python
class DNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

def reverse_doubly(head):
    new_head = None
    curr = head
    while curr:
        curr.prev, curr.next = curr.next, curr.prev
        new_head = curr
        curr = curr.prev
    return new_head

a, b, c = DNode(1), DNode(2), DNode(3)
a.next, b.prev, b.next, c.prev = b, a, c, b
node = reverse_doubly(a)
while node:
    print(node.val, "prev:", node.prev.val if node.prev else None, "next:", node.next.val if node.next else None)
    node = node.next
```

<!-- output -->
```text
3 prev: None next: 2
2 prev: 3 next: 1
1 prev: 2 next: None
```
<!-- /output -->

</details>

---

## 9.5 合併兩條排序好的 linked list【常考】

<!-- solution: ch09_05_merge_two_lists -->

> 練習：[`practice/ch09_05_merge_two_lists.py`](practice/ch09_05_merge_two_lists.py) · 自我檢查：`python3 scripts/check.py ch09_05`

### 1. 題目

`l1` 和 `l2` 都已經由小到大排好，把它們合併成一條一樣由小到大的 linked list，回傳頭節點。（LeetCode 21）

| 輸入 | 輸出 |
|---|---|
| `1 → 3 → 5` 和 `2 → 4 → 6 → 8` | `1 → 2 → 3 → 4 → 5 → 6 → 8` |
| `None` 和 `1 → 2` | `1 → 2` |
| `None` 和 `None` | `None` |

陣列的版本是 [6.5 合併兩個已排序的陣列](06-arrays.md#65-合併兩個已排序的陣列常考)，想法一樣。

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 要回傳的是合併後的**頭節點**；dummy 只是幫忙用的，不能把它一起回傳。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以直接把原本的節點接起來，還是要建新的節點？ | 接原本的節點不用新的空間；建新的要 O(m + n) | 接原本的節點 |
| 其中一條或兩條是空的？ | 迴圈一開始就結束，要靠最後「接上剩下的」處理 | 可能 |
| 兩邊有一樣的值時先放哪個？ | 不影響答案；`<=` 會先放 `l1` 的 | 可以有重複 |

</details>

### 3. 規律與做法

- 跟陣列版一樣是雙指標：`l1`、`l2` 分別指著兩邊還沒接的第一個節點，每次把比較小的那個**接到** `tail` 後面，那一邊往前一格，`tail` 也往前一格。
- 結果的頭還不知道是誰，所以先放一個 dummy，`tail` 從 dummy 開始，最後回傳 `dummy.next`。
- 一邊接完時，另一邊剩下的**整段**本來就連在一起，而且都比較大，`tail.next = l1 or l2` 接一次就好，不用像陣列一樣一個一個搬。`l1 or l2` 的意思是：`l1` 是 `None` 就拿 `l2`，否則拿 `l1`。
- **遞迴的想法**：兩個頭比較小的那個一定是答案的頭，它的 `next` 接上「剩下的部分合併的結果」。

### 4. 程式

**最直覺：倒進 list 排序再重建**

```python
def merge_two_lists_copy(l1, l2):
    return build_list(sorted(to_list(l1) + to_list(l2)))
```

用的是 9.1 的 `to_list` 和 `build_list`。好寫，但沒有用到「已經排好」這個條件，而且建了新的節點。

**解法一：dummy + tail**（面試的主解）

```python
def merge_two_lists(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next
```

**解法二：遞迴**

```python
def merge_two_lists_recursive(l1, l2):
    if l1 is None:
        return l2
    if l2 is None:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_lists_recursive(l1.next, l2)
        return l1
    l2.next = merge_two_lists_recursive(l1, l2.next)
    return l2
```

呼叫樹（參數是呼叫當下的樣子，回傳值是最後的樣子）。每一層回傳這一層比較小的那個頭，接上下一層合併好的結果：

<!-- gen: calls(merge_two_lists_recursive(build_list([1, 3]), build_list([2, 4]))) -->

```text
merge_two_lists_recursive(1 → 3, 2 → 4) → 1 → 2 → 3 → 4
└── merge_two_lists_recursive(3, 2 → 4) → 2 → 3 → 4
    └── merge_two_lists_recursive(3, 4) → 3 → 4
        └── merge_two_lists_recursive(None, 4) → 4

共呼叫 4 次
```

<!-- /gen -->

```python
print(merge_two_lists_copy(build_list([1, 3, 5]), build_list([2, 4, 6, 8])))
print(merge_two_lists(build_list([1, 3, 5]), build_list([2, 4, 6, 8])))
print(merge_two_lists_recursive(build_list([1, 3, 5]), build_list([2, 4, 6, 8])))
print(merge_two_lists(None, build_list([1, 2])), merge_two_lists(None, None))
```

<!-- output -->
```text
1 → 2 → 3 → 4 → 5 → 6 → 8
1 → 2 → 3 → 4 → 5 → 6 → 8
1 → 2 → 3 → 4 → 5 → 6 → 8
1 → 2 None
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 倒進 list 排序再重建 | O((m + n) log(m + n)) | O(m + n) |
| dummy + tail | O(m + n) | O(1)（只改箭頭，沒有新節點） |
| 遞迴 | O(m + n) | O(m + n)（遞迴深度） |

**一句話怎麼講**：「每個節點只接一次，時間 O(m + n)；直接改原本節點的 `next`，不用新的空間，O(1)。這是 linked list 比陣列版好的地方：剩下的一整段一次就接上了。」

### 6. 常見錯誤

**錯誤 1：忘了接剩下的**

<details>
<summary>程式和執行結果</summary>

```python
def merge_forget_rest(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    return dummy.next

print(merge_forget_rest(build_list([1, 3, 5]), build_list([2, 4, 6, 8])))
```

<!-- output -->
```text
1 → 2 → 3 → 4 → 5
```
<!-- /output -->

`l1` 接完時 `l2` 還剩 6 → 8，沒接上就不見了。

</details>

**錯誤 2：回傳 `dummy` 而不是 `dummy.next`**

<details>
<summary>程式和執行結果</summary>

```python
def merge_return_dummy(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy

print(merge_return_dummy(build_list([1, 3]), build_list([2, 4])))
```

<!-- output -->
```text
0 → 1 → 2 → 3 → 4
```
<!-- /output -->

dummy 自己的值 0 跑進答案裡了。

</details>

**錯誤 3：忘了 `tail = tail.next`**

<details>
<summary>程式和執行結果</summary>

```python
def merge_forget_tail(l1, l2):
    dummy = ListNode(0)
    tail = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
    tail.next = l1 or l2
    return dummy.next

print(merge_forget_tail(build_list([1, 3, 5]), build_list([2, 4, 6, 8])))
```

<!-- output -->
```text
6 → 8
```
<!-- /output -->

`tail` 一直停在 dummy，每一圈都只是把 `dummy.next` 換掉，前面接的全部被蓋掉，最後只剩迴圈結束後接上去的 6 → 8。

</details>

### 7. 追問與變化題

**追問 1：合併 k 條排好的 linked list？**（LeetCode 23）

<details>
<summary>答案</summary>

最簡單：拿 `merge_two_lists` 一條一條合併進來。總共 N 個節點時，最壞是 O(kN)。

```python
def merge_k_lists(lists):
    result = None
    for head in lists:
        result = merge_two_lists(result, head)
    return result

print(merge_k_lists([build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]))
```

<!-- output -->
```text
1 → 1 → 2 → 3 → 4 → 4 → 5 → 6
```
<!-- /output -->

更快的做法是用 `heapq`：heap 裡放每條 list 目前的頭，每次拿出最小的接上，再把它的下一個放進去，時間 O(N log k)。

```python
import heapq

def merge_k_lists_heap(lists):
    heap = [(head.val, i, head) for i, head in enumerate(lists) if head]
    heapq.heapify(heap)
    dummy = tail = ListNode(0)
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next

print(merge_k_lists_heap([build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]))
```

<!-- output -->
```text
1 → 1 → 2 → 3 → 4 → 4 → 5 → 6
```
<!-- /output -->

tuple 裡放 `i`，是為了值一樣時改比 `i`，不會去比兩個 `ListNode`（它們沒有定義大小）。

</details>

**追問 2：跟陣列版（6.5）差在哪？**

<details>
<summary>答案</summary>

想法一樣是雙指標，每次拿比較小的。差別是 linked list 把**原本的節點**接起來，不用新的空間，剩下的一整段也只要接一次；陣列版要建一個新的 list，剩下的要一個一個複製過去。

</details>

---

## 9.6 找中間節點【常考】

<!-- solution: ch09_06_middle_node -->

> 練習：[`practice/ch09_06_middle_node.py`](practice/ch09_06_middle_node.py) · 自我檢查：`python3 scripts/check.py ch09_06`

### 1. 題目

給一條 linked list 的頭節點 `head`，回傳**中間的節點**；節點有偶數個時，回傳中間偏右的那一個。（LeetCode 876）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3 → 4 → 5` | 節點 3 |
| `1 → 2 → 3 → 4` | 節點 3（中間有 2 和 3，回傳偏右的） |
| `7` | 節點 7 |
| `None` | `None` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 回傳的是**節點**，不是值；`print` 出來會是從中間開始的整條 list（`3 → 4 → 5`）。
- 偶數個時題目要偏右的那個；起點差一格，答案就會變成偏左（見錯誤 2）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 偶數個時要偏左還是偏右？ | 兩種寫法只差一點點 | 偏右（LeetCode 876） |
| 空的 list 回傳什麼？ | `None` 進來不能拿 `.next` | `None` |
| 可以先數長度（走兩次）嗎？ | 只能走一次的話就要用快慢指標 | 可以，但主解只走一次 |

</details>

### 3. 規律與做法

- **最直覺**：先走一次數出 n，再從頭走 `n // 2` 步。n = 5 走 2 步到節點 3；n = 4 也走 2 步到節點 3（偏右）。要走兩次。
- **快慢指標**：`slow` 一次走一步、`fast` 一次走兩步，`fast` 走過的距離永遠是 `slow` 的兩倍。`fast` 走到底時，`slow` 剛好走了一半。
- 迴圈條件 `while fast and fast.next`：`fast` 要能再走兩步，`fast` 和 `fast.next` 都不能是 `None`。奇數個時 `fast` 停在最後一個節點上，偶數個時 `fast` 走過頭變成 `None`：

```python
for values in ([1, 2, 3, 4, 5], [1, 2, 3, 4]):
    slow = fast = build_list(values)
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    print(values, "slow 停在", slow.val, "fast 停在", fast.val if fast else None)
```

<!-- output -->
```text
[1, 2, 3, 4, 5] slow 停在 3 fast 停在 5
[1, 2, 3, 4] slow 停在 3 fast 停在 None
```
<!-- /output -->

### 4. 程式

**最直覺：先數長度**

```python
def middle_node_count(head):
    n = 0
    node = head
    while node:
        n += 1
        node = node.next
    node = head
    for _ in range(n // 2):
        node = node.next
    return node
```

數完之後 `node` 已經走到 `None`，第二次走之前要記得 `node = head` 從頭開始。

**解法：快慢指標**（面試的主解）

```python
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

```python
head = build_list([1, 2, 3, 4, 5])
print(middle_node(head))
print(middle_node(head).val, middle_node_count(head).val)
head = build_list([1, 2, 3, 4])
print(middle_node(head).val, middle_node_count(head).val)
print(middle_node(build_list([7])).val, middle_node(None))
```

<!-- output -->
```text
3 → 4 → 5
3 3
3 3
7 None
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 先數長度 | O(n)（走一次半） | O(1) |
| 快慢指標 | O(n)（走一次） | O(1) |

**一句話怎麼講**：「`fast` 走到底就停，總共走 n 步左右，時間 O(n)；只用兩個指標，空間 O(1)。先數長度也是 O(n)，只是要多走半次。」

### 6. 常見錯誤

**錯誤 1：只檢查 `fast.next`**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def middle_check_next_only(head):
    slow = fast = head
    while fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

print(middle_check_next_only(build_list([1, 2, 3, 4, 5])).val)
print(middle_check_next_only(build_list([1, 2, 3, 4])).val)
```

<!-- output -->
```text
3
AttributeError: 'NoneType' object has no attribute 'next'
```
<!-- /output -->

奇數個剛好沒事；偶數個時 `fast` 走過頭變成 `None`，下一圈檢查 `fast.next` 就出錯。空的 list 也是一進迴圈就出錯。

</details>

**錯誤 2：`fast` 從 `head.next` 開始**

<details>
<summary>程式和執行結果</summary>

```python
def middle_fast_ahead(head):
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

print(middle_fast_ahead(build_list([1, 2, 3, 4, 5])).val)
print(middle_fast_ahead(build_list([1, 2, 3, 4])).val)
```

<!-- output -->
```text
3
2
```
<!-- /output -->

奇數個時一樣是 3，偶數個時變成偏左的 2。起點只差一格，答案就不同；而且 `head` 是 `None` 時，`head.next` 會直接出錯。

</details>

### 7. 追問與變化題

**追問 1：偶數個時要中間偏左的？**

<details>
<summary>答案</summary>

讓 `fast` 少走一步就停：條件改成 `fast.next and fast.next.next`，前面再加 `fast` 擋掉空的 list。

```python
def middle_node_left(head):
    slow = fast = head
    while fast and fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow

print(middle_node_left(build_list([1, 2, 3, 4, 5])).val)
print(middle_node_left(build_list([1, 2, 3, 4])).val)
print(middle_node_left(build_list([1, 2])).val, middle_node_left(None))
```

<!-- output -->
```text
3
2
1 None
```
<!-- /output -->

錯誤 2 的 `fast = head.next` 也會得到偏左的那個，但要另外擋 `head` 是 `None` 的情況。

</details>

**追問 2：判斷 linked list 是不是回文？**（LeetCode 234）

<details>
<summary>答案</summary>

最直覺是倒進 Python list，再比 `vals == vals[::-1]`，空間 O(n)。只用 O(1) 空間的做法分三步：快慢指標找中間 → 把後半段反轉（9.4 的三個指標）→ 前半段和後半段一個一個比。

```python
def is_palindrome_list(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    prev = None
    while slow:
        nxt = slow.next
        slow.next = prev
        prev = slow
        slow = nxt
    left, right = head, prev
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True

for values in ([1, 2, 2, 1], [1, 2, 3, 2, 1], [1, 2], []):
    print(values, is_palindrome_list(build_list(values)))
```

<!-- output -->
```text
[1, 2, 2, 1] True
[1, 2, 3, 2, 1] True
[1, 2] False
[] True
```
<!-- /output -->

這個寫法會改到原本的 list（後半段被反轉了），面試時要說出來；需要的話，比完再把後半段反轉回去。

</details>

---

## 9.7 判斷 linked list 有沒有環【常考】

<!-- solution: ch09_07_linked_list_cycle -->

> 練習：[`practice/ch09_07_linked_list_cycle.py`](practice/ch09_07_linked_list_cycle.py) · 自我檢查：`python3 scripts/check.py ch09_07`

### 1. 題目

給一條 linked list 的頭節點 `head`。最後一個節點的 `next` 可能不是 `None`，而是接回前面的某個節點，形成一個環。有環回傳 `True`，沒有回傳 `False`。（LeetCode 141）

| 輸入 | 輸出 |
|---|---|
| `3 → 2 → 0 → -4`，`-4` 的 `next` 接回 `2` | `True` |
| `1 → 2`，`2` 的 `next` 接回 `1` | `True` |
| `1 → 2 → 3`（最後是 `None`） | `False` |
| `None` | `False` |

講義裡這樣做出一個有環的 list。有環的 list 不能直接 `print`：`__repr__` 會一直繞下去停不下來，所以這裡只走 7 步：

```python
head = build_list([3, 2, 0, -4])
head.next.next.next.next = head.next
node = head
for _ in range(7):
    print(node.val, end=" ")
    node = node.next
print()
```

<!-- output -->
```text
3 2 0 -4 2 0 -4
```
<!-- /output -->

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 環不一定接回頭，可能接回中間任何一個節點，也可能是最後一個節點自己接自己。
- 要比的是**是不是同一個節點**，不是值一不一樣；值重複不代表有環。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用額外的空間嗎？ | 可以的話用 set 最直覺；不行就要快慢指標 | 可以，但主解只用 O(1) |
| 可以改節點嗎（例如做記號）？ | 做記號會破壞原本的資料 | 不行 |
| 空的 list、只有一個節點？ | `None` 不能拿 `.next`；一個節點也可能自己接自己 | 都可能 |

</details>

### 3. 規律與做法

- 沒有環的話，一直走一定會走到 `None`；有環的話會在環裡一直繞，`while node:` 永遠不會停。所以不能「走到底再說」。
- **最直覺**：走的時候把每個**節點**放進 set，走到一個已經在 set 裡的節點，就是繞回來了。`ListNode` 沒有定義 `__eq__`，set 比的是「是不是同一個節點物件」，剛好是我們要的。
- **快慢指標**：`slow` 一次一步、`fast` 一次兩步。沒有環時 `fast` 會先走到 `None`；有環時兩個最後都會在環裡繞，`fast` 每走一次就比 `slow` 多靠近一格，一定會追上。
- 比的是同一個節點，所以用 `slow is fast`。

### 4. 程式

**最直覺：set 記住走過的節點**

```python
def has_cycle_seen(head):
    seen = set()
    node = head
    while node:
        if node in seen:
            return True
        seen.add(node)
        node = node.next
    return False
```

**解法：快慢指標**（面試的主解）

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

```python
cyc = build_list([3, 2, 0, -4])
cyc.next.next.next.next = cyc.next
self_loop = build_list([1])
self_loop.next = self_loop
for head in (cyc, self_loop, build_list([1, 2, 3]), build_list([1, 2, 1]), None):
    print(has_cycle_seen(head), has_cycle(head))
```

<!-- output -->
```text
True True
True True
False False
False False
False False
```
<!-- /output -->

前兩個有環（`-4` 接回 2、一個節點自己接自己），後三個沒有。`1 → 2 → 1` 的值有重複，但沒有環。

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| set 記住走過的節點 | O(n) | O(n) |
| 快慢指標 | O(n) | O(1) |

**一句話怎麼講**：「沒有環時 `fast` 走 n/2 次就到底；有環時兩個都進環以後，`fast` 每一步追近一格，最多再走一圈就追上，所以時間 O(n)；只用兩個指標，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：set 存的是值**

<details>
<summary>程式和執行結果</summary>

```python
def has_cycle_by_value(head):
    seen = set()
    node = head
    while node:
        if node.val in seen:
            return True
        seen.add(node.val)
        node = node.next
    return False

print(has_cycle_by_value(build_list([1, 2, 1])))
```

<!-- output -->
```text
True
```
<!-- /output -->

沒有環，但值 1 出現了兩次，就被當成繞回來了。

</details>

**錯誤 2：先比再走**

<details>
<summary>程式和執行結果</summary>

```python
def has_cycle_compare_first(head):
    slow = fast = head
    while fast and fast.next:
        if slow is fast:
            return True
        slow = slow.next
        fast = fast.next.next
    return False

print(has_cycle_compare_first(build_list([1, 2, 3])))
```

<!-- output -->
```text
True
```
<!-- /output -->

一開始兩個都在 `head`，還沒走就比，一定是同一個。要先走再比。

</details>

### 7. 追問與變化題

**追問 1：找出環從哪個節點開始？**（LeetCode 142）

<details>
<summary>答案</summary>

相遇之後，讓一個指標回到 `head`，兩個都改成一次走一步，再次相遇的地方就是環的起點：

```python
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            p = head
            while p is not slow:
                p = p.next
                slow = slow.next
            return p
    return None

cyc = build_list([3, 2, 0, -4])
cyc.next.next.next.next = cyc.next
print(cycle_start(cyc).val, cycle_start(build_list([1, 2, 3])))
```

<!-- output -->
```text
2 None
```
<!-- /output -->

為什麼：設頭到環起點的距離是 a、環起點到相遇點是 b、環的長度是 c。相遇時 `slow` 走了 a + b，`fast` 走了 2(a + b)，`fast` 多走的 a + b 剛好是整數圈 k × c，所以 a = k × c − b：從相遇點再走 a 步，就會回到環的起點，跟從頭走 a 步的指標碰在一起。面試講到「相遇後一個回頭、一起一步一步走」通常就夠了。

</details>

**追問 2：`fast` 一次走兩步，會不會剛好跳過 `slow`？**

<details>
<summary>答案</summary>

不會。兩個都在環裡之後，看 `fast` 落後 `slow` 幾格：每走一次，`slow` 前進一格、`fast` 前進兩格，落後的格數少 1，例如 3、2、1、0，一格一格減，不會從 1 直接跳過 0。

</details>

---

## 9.8 刪除倒數第 n 個節點【加分】

<!-- solution: ch09_08_remove_nth_from_end -->

> 練習：[`practice/ch09_08_remove_nth_from_end.py`](practice/ch09_08_remove_nth_from_end.py) · 自我檢查：`python3 scripts/check.py ch09_08`

### 1. 題目

給一條 linked list 的頭節點 `head` 和 `n`，刪掉**倒數**第 n 個節點，回傳頭節點。`n` 一定介於 1 和節點數之間。（LeetCode 19）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3 → 4 → 5`，`n = 2` | `1 → 2 → 3 → 5` |
| `1 → 2 → 3 → 4 → 5`，`n = 5` | `2 → 3 → 4 → 5`（刪的是頭） |
| `1`，`n = 1` | `None` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 倒數第 1 個是最後一個節點。
- `n` 等於節點數時，要刪的是頭。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| `n` 會比節點數大嗎？ | 大的話沒東西可以刪，要決定怎麼處理（見追問 2） | 不會 |
| 只能走一次 list 嗎？ | 只能走一次就要用快慢指標 | 主解只走一次 |
| 刪的是頭怎麼辦？ | 頭沒有前一個節點 | 用 dummy |

</details>

### 3. 規律與做法

- 要刪一個節點，得站在它的**前一個**（跟 9.2 一樣）；頭也可能被刪，所以接一個 dummy。
- **最直覺**：先走一次數出長度 L。倒數第 n 個就是正數第 L − n + 1 個，從 dummy 走 L − n 步，剛好停在它的前一個。
- **快慢指標**：`fast` 先從 dummy 走 n 步，`slow` 留在 dummy，兩個之間就差了 n 步；之後一起走，`fast` 走到最後一個節點時，`slow` 剛好停在倒數第 n 個的前一個：

```python
dummy = ListNode(0, build_list([1, 2, 3, 4, 5]))
slow = fast = dummy
for _ in range(2):
    fast = fast.next
while fast.next:
    slow = slow.next
    fast = fast.next
print("fast 停在", fast.val, "slow 停在", slow.val, "要刪的是", slow.next.val)
```

<!-- output -->
```text
fast 停在 5 slow 停在 3 要刪的是 4
```
<!-- /output -->

### 4. 程式

**最直覺：先數長度**

```python
def remove_nth_from_end_count(head, n):
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(length - n):
        prev = prev.next
    prev.next = prev.next.next
    return dummy.next
```

**解法：快慢指標，只走一次**（面試的主解）

```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next
```

```python
print(remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 2))
print(remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 5))
print(remove_nth_from_end(build_list([1]), 1))
print(remove_nth_from_end_count(build_list([1, 2, 3, 4, 5]), 2))
```

<!-- output -->
```text
1 → 2 → 3 → 5
2 → 3 → 4 → 5
None
1 → 2 → 3 → 5
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 先數長度 | O(L)（走兩次） | O(1) |
| 快慢指標 | O(L)（走一次） | O(1) |

**一句話怎麼講**：「`fast` 從頭走到尾一次，時間 O(L)；只用兩個指標和一個 dummy，空間 O(1)。先數長度也是 O(L)，只是要走兩次。」

### 6. 常見錯誤

**錯誤 1：沒有 dummy，刪頭時出錯**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error AttributeError -->

```python
def remove_nth_no_dummy(head, n):
    slow = fast = head
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return head

print(remove_nth_no_dummy(build_list([1, 2, 3, 4, 5]), 2))
print(remove_nth_no_dummy(build_list([1, 2, 3, 4, 5]), 5))
```

<!-- output -->
```text
1 → 2 → 3 → 5
AttributeError: 'NoneType' object has no attribute 'next'
```
<!-- /output -->

`n = 2` 是對的；`n = 5` 時 `fast` 先走 5 步就走出 list 變成 `None`，`fast.next` 出錯。就算不出錯，`slow` 從頭開始，也停不到頭的「前一個」，頭刪不掉。

</details>

**錯誤 2：`while fast:` 多走一步**

<details>
<summary>程式和執行結果</summary>

```python
def remove_nth_off_by_one(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next

print(remove_nth_off_by_one(build_list([1, 2, 3, 4, 5]), 2))
```

<!-- output -->
```text
1 → 2 → 3 → 4
```
<!-- /output -->

`fast` 走到 `None` 才停，`slow` 也跟著多走一步，停在要刪的節點 4 **上面**，刪掉的是它的下一個 5。

</details>

### 7. 追問與變化題

**追問 1：只要找到倒數第 n 個節點，不刪？**

<details>
<summary>答案</summary>

不用刪就不需要停在前一個，也不需要 dummy：`fast` 從 `head` 先走 n 步，再一起走到 `fast` 是 `None`，`slow` 就停在倒數第 n 個上。

```python
def nth_from_end(head, n):
    slow = fast = head
    for _ in range(n):
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    return slow

print(nth_from_end(build_list([1, 2, 3, 4, 5]), 2).val)
print(nth_from_end(build_list([1, 2, 3, 4, 5]), 5).val)
```

<!-- output -->
```text
4
1
```
<!-- /output -->

這裡的 `while fast:` 是對的，因為要停在那個節點**上面**；錯誤 2 錯在要刪除時應該停在前一個。

</details>

**追問 2：`n` 可能比節點數大？**

<details>
<summary>答案</summary>

先問要怎麼處理，通常是什麼都不刪、原樣回傳。在 `fast` 先走的時候檢查，走不到 n 步就代表 n 太大：

```python
def remove_nth_safe(head, n):
    dummy = ListNode(0, head)
    slow = fast = dummy
    for _ in range(n):
        if fast.next is None:
            return head
        fast = fast.next
    while fast.next:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next

print(remove_nth_safe(build_list([1, 2, 3]), 5))
print(remove_nth_safe(build_list([1, 2, 3]), 3))
```

<!-- output -->
```text
1 → 2 → 3
2 → 3
```
<!-- /output -->

</details>
