# 第 8 章 Linked list【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 8.1 | [建立和走訪 linked list](#81-建立和走訪-linked-list常考) | 【常考】 |
| 8.2 | [刪除指定值的節點](#82-刪除指定值的節點常考) | 【常考】 |
| 8.3 | [刪除排序 linked list 裡的重複值](#83-刪除排序-linked-list-裡的重複值常考) | 【常考】 |
| 8.4 | [反轉 linked list](#84-反轉-linked-list常考) | 【常考】 |
| 8.5 | [合併兩條排序好的 linked list](#85-合併兩條排序好的-linked-list常考) | 【常考】 |
| 8.6 | [找中間節點](#86-找中間節點常考) | 【常考】 |
| 8.7 | [判斷 linked list 有沒有環](#87-判斷-linked-list-有沒有環常考) | 【常考】 |
| 8.8 | [刪除倒數第 n 個節點](#88-刪除倒數第-n-個節點加分) | 【加分】 |

---

## 8.1 建立和走訪 linked list【常考】

<!-- solution: ch08_01_linked_list_basics -->

> 練習：[`practice/ch08_01_linked_list_basics.py`](practice/ch08_01_linked_list_basics.py) · 自我檢查：`python3 scripts/check.py ch08_01`

### 題目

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

<details>
<summary>解法</summary>

**最直覺：第一個節點特別處理**（O(n) 時間、O(n) 空間）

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

**解法：dummy 節點**（面試的主解；O(n) 時間、O(n) 空間）

```python
def build_list(values):
    dummy = ListNode(0)
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next
```

**走訪：轉回 Python list**（O(n) 時間、O(n) 空間）

```python
def to_list(head):
    vals = []
    node = head
    while node:
        vals.append(node.val)
        node = node.next
    return vals
```

**算長度，解法一：迴圈**（O(n) 時間、O(1) 空間）

```python
def list_length(head):
    count = 0
    node = head
    while node:
        count += 1
        node = node.next
    return count
```

**算長度，解法二：遞迴**（O(n) 時間、O(n) 空間）

```python
def list_length_recursive(head):
    if head is None:
        return 0
    return 1 + list_length_recursive(head.next)
```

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

</details>

---

## 8.2 刪除指定值的節點【常考】

<!-- solution: ch08_02_remove_value -->

> 練習：[`practice/ch08_02_remove_value.py`](practice/ch08_02_remove_value.py) · 自我檢查：`python3 scripts/check.py ch08_02`

### 題目

給一條 linked list 的頭節點 `head` 和一個值 `val`，刪掉**所有**值等於 `val` 的節點，回傳新的頭節點。（LeetCode 203）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 6 → 3 → 6`，`val = 6` | `1 → 2 → 3` |
| `6 → 6 → 1`，`val = 6` | `1` |
| `7 → 7`，`val = 7` | `None` |
| `None`，`val = 1` | `None` |

<details>
<summary>解法</summary>

**最直覺：先跳過開頭要刪的節點**（O(n) 時間、O(1) 空間）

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

**解法：dummy 節點**（面試的主解；O(n) 時間、O(1) 空間）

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

</details>

---

## 8.3 刪除排序 linked list 裡的重複值【常考】

<!-- solution: ch08_03_remove_duplicates -->

> 練習：[`practice/ch08_03_remove_duplicates.py`](practice/ch08_03_remove_duplicates.py) · 自我檢查：`python3 scripts/check.py ch08_03`

### 題目

給一條已經**由小到大排好**的 linked list，刪掉重複的值，讓每個值只留一個，回傳頭節點。（LeetCode 83）

| 輸入 | 輸出 |
|---|---|
| `1 → 1 → 2` | `1 → 2` |
| `1 → 1 → 2 → 3 → 3` | `1 → 2 → 3` |
| `2 → 2 → 2` | `2` |
| `None` | `None` |

<details>
<summary>解法</summary>

**最直覺：用 set 記住看過的值**（O(n) 時間、O(n) 空間）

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

**解法：只比相鄰的**（面試的主解；O(n) 時間、O(1) 空間）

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

</details>

---

## 8.4 反轉 linked list【常考】

<!-- solution: ch08_04_reverse_linked_list -->

> 練習：[`practice/ch08_04_reverse_linked_list.py`](practice/ch08_04_reverse_linked_list.py) · 自我檢查：`python3 scripts/check.py ch08_04`

### 題目

給一條 singly linked list 的頭節點 `head`，把整條 list 反轉，回傳新的頭節點。

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3` | `3 → 2 → 1` |
| `None`（空的 list） | `None` |
| `7`（只有一個節點） | `7` |

節點的定義和 `build_list` 見 [8.1](#81-建立和走訪-linked-list常考)。

<details>
<summary>解法</summary>

**最直覺：倒進 list 再重建**（O(n) 時間、O(n) 空間）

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

**解法一：迴圈，原地把箭頭轉向**（面試的主解；O(n) 時間、O(1) 空間）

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

**解法二：遞迴**（O(n) 時間、O(n) 空間）

```python
def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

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

</details>

---

## 8.5 合併兩條排序好的 linked list【常考】

<!-- solution: ch08_05_merge_two_lists -->

> 練習：[`practice/ch08_05_merge_two_lists.py`](practice/ch08_05_merge_two_lists.py) · 自我檢查：`python3 scripts/check.py ch08_05`

### 題目

`l1` 和 `l2` 都已經由小到大排好，把它們合併成一條一樣由小到大的 linked list，回傳頭節點。（LeetCode 21）

| 輸入 | 輸出 |
|---|---|
| `1 → 3 → 5` 和 `2 → 4 → 6 → 8` | `1 → 2 → 3 → 4 → 5 → 6 → 8` |
| `None` 和 `1 → 2` | `1 → 2` |
| `None` 和 `None` | `None` |

陣列的版本是 [5.5 合併兩個已排序的陣列](05-arrays.md#55-合併兩個已排序的陣列常考)，想法一樣。

<details>
<summary>解法</summary>

**最直覺：倒進 list 排序再重建**（O((m + n) log(m + n)) 時間、O(m + n) 空間）

```python
def merge_two_lists_copy(l1, l2):
    return build_list(sorted(to_list(l1) + to_list(l2)))
```

**解法一：dummy + tail**（面試的主解；O(m + n) 時間、O(1) 空間）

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

**解法二：遞迴**（O(m + n) 時間、O(m + n) 空間）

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

</details>

---

## 8.6 找中間節點【常考】

<!-- solution: ch08_06_middle_node -->

> 練習：[`practice/ch08_06_middle_node.py`](practice/ch08_06_middle_node.py) · 自我檢查：`python3 scripts/check.py ch08_06`

### 題目

給一條 linked list 的頭節點 `head`，回傳**中間的節點**；節點有偶數個時，回傳中間偏右的那一個。（LeetCode 876）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3 → 4 → 5` | 節點 3 |
| `1 → 2 → 3 → 4` | 節點 3（中間有 2 和 3，回傳偏右的） |
| `7` | 節點 7 |
| `None` | `None` |

<details>
<summary>解法</summary>

**最直覺：先數長度**（O(n) 時間、O(1) 空間）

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

**解法：快慢指標**（面試的主解；O(n) 時間、O(1) 空間）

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

</details>

---

## 8.7 判斷 linked list 有沒有環【常考】

<!-- solution: ch08_07_linked_list_cycle -->

> 練習：[`practice/ch08_07_linked_list_cycle.py`](practice/ch08_07_linked_list_cycle.py) · 自我檢查：`python3 scripts/check.py ch08_07`

### 題目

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

<details>
<summary>解法</summary>

**最直覺：set 記住走過的節點**（O(n) 時間、O(n) 空間）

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

**解法：快慢指標**（面試的主解；O(n) 時間、O(1) 空間）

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

</details>

---

## 8.8 刪除倒數第 n 個節點【加分】

<!-- solution: ch08_08_remove_nth_from_end -->

> 練習：[`practice/ch08_08_remove_nth_from_end.py`](practice/ch08_08_remove_nth_from_end.py) · 自我檢查：`python3 scripts/check.py ch08_08`

### 題目

給一條 linked list 的頭節點 `head` 和 `n`，刪掉**倒數**第 n 個節點，回傳頭節點。`n` 一定介於 1 和節點數之間。（LeetCode 19）

| 輸入 | 輸出 |
|---|---|
| `1 → 2 → 3 → 4 → 5`，`n = 2` | `1 → 2 → 3 → 5` |
| `1 → 2 → 3 → 4 → 5`，`n = 5` | `2 → 3 → 4 → 5`（刪的是頭） |
| `1`，`n = 1` | `None` |

<details>
<summary>解法</summary>

**最直覺：先數長度**（O(L) 時間、O(1) 空間，L 是節點數）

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

**解法：快慢指標，只走一次**（面試的主解；O(L) 時間、O(1) 空間）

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

</details>
