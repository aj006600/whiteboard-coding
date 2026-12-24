# 第 7 章 搜尋與排序【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 7.1 | [線性搜尋](#71-線性搜尋常考) | 【常考】 |
| 7.2 | [二分搜尋](#72-二分搜尋常考) | 【常考】 |
| 7.3 | [氣泡排序](#73-氣泡排序常考) | 【常考】 |
| 7.4 | [選擇排序](#74-選擇排序常考) | 【常考】 |
| 7.5 | [插入排序](#75-插入排序常考) | 【常考】 |
| 7.6 | [合併區間](#76-合併區間常考) | 【常考】 |
| 7.7 | [會議室](#77-會議室常考) | 【常考】 |
| 7.8 | [合併排序與快速排序](#78-合併排序與快速排序加分) | 【加分】 |

---

## 7.1 線性搜尋【常考】

<!-- solution: ch07_01_linear_search -->

> 練習：[`practice/ch07_01_linear_search.py`](practice/ch07_01_linear_search.py) · 自我檢查：`python3 scripts/check.py ch07_01`

### 題目

在 list `nums` 裡找 `target`，回傳它**第一次**出現的 index；找不到回傳 -1。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `nums = [4, 2, 7, 2], target = 2` | `1` | 有兩個 2，回傳第一個 |
| `nums = [4, 2, 7, 2], target = 5` | `-1` | 找不到 |
| `nums = [], target = 1` | `-1` | 空 list |

<details>
<summary>解法</summary>

**用內建**（O(n) 時間、O(1) 空間）

```python
def linear_search_builtin(nums, target):
    if target in nums:
        return nums.index(target)
    return -1
```

**不用內建：從頭一個一個比**（O(n) 時間、O(1) 空間）

```python
def linear_search_loop(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1
```

```python
print(linear_search_builtin([4, 2, 7, 2], 2), linear_search_loop([4, 2, 7, 2], 2))
print(linear_search_builtin([4, 2, 7, 2], 5), linear_search_loop([4, 2, 7, 2], 5))
print(linear_search_builtin([], 1), linear_search_loop([], 1))
```

<!-- output -->
```text
1 1
-1 -1
-1 -1
```
<!-- /output -->

</details>

---

## 7.2 二分搜尋【常考】

<!-- solution: ch07_02_binary_search -->

> 練習：[`practice/ch07_02_binary_search.py`](practice/ch07_02_binary_search.py) · 自我檢查：`python3 scripts/check.py ch07_02`

### 題目

`nums` 已經**由小到大排好**，而且沒有重複的數字。找 `target` 的 index，找不到回傳 -1。

| 輸入 | 輸出 |
|---|---|
| `nums = [1, 3, 5, 7, 9, 11], target = 7` | `3` |
| `nums = [1, 3, 5, 7, 9, 11], target = 4` | `-1` |
| `nums = [], target = 1` | `-1` |

<details>
<summary>解法</summary>

**用內建：`bisect_left`**（O(log n) 時間、O(1) 空間）

```python
from bisect import bisect_left


def binary_search_builtin(nums, target):
    i = bisect_left(nums, target)
    if i < len(nums) and nums[i] == target:
        return i
    return -1
```

**解法一：迴圈（閉區間）**（O(log n) 時間、O(1) 空間）

```python
def binary_search_loop(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

**解法二：遞迴**（O(log n) 時間、O(log n) 空間）

```python
def binary_search_recursive(nums, target, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, hi)
    return binary_search_recursive(nums, target, lo, mid - 1)
```

```python
nums = [1, 3, 5, 7, 9, 11]
for target in (7, 4, 1, 11, 12):
    print(target, binary_search_builtin(nums, target), binary_search_loop(nums, target), binary_search_recursive(nums, target))
print(binary_search_loop([], 1), binary_search_loop([5], 5))
```

<!-- output -->
```text
7 3 3 3
4 -1 -1 -1
1 0 0 0
11 5 5 5
12 -1 -1 -1
-1 0
```
<!-- /output -->

</details>

---

## 7.3 氣泡排序【常考】

<!-- solution: ch07_03_bubble_sort -->

> 練習：[`practice/ch07_03_bubble_sort.py`](practice/ch07_03_bubble_sort.py) · 自我檢查：`python3 scripts/check.py ch07_03`

### 題目

不用 `sorted()` 和 `list.sort()`，把 `nums` 由小到大排好。原地修改 `nums`，並回傳同一個 list。

| 輸入 | 輸出 |
|---|---|
| `[5, 1, 4, 2, 8]` | `[1, 2, 4, 5, 8]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**解法一：基本版**（O(n²) 時間、O(1) 空間）

```python
def bubble_sort_basic(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums
```

**解法二：整輪沒交換就提早結束**（最壞 O(n²)、已排好 O(n) 時間、O(1) 空間）

```python
def bubble_sort_early_exit(nums):
    n = len(nums)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums
```

```python
print(bubble_sort_basic([5, 1, 4, 2, 8]), bubble_sort_early_exit([5, 1, 4, 2, 8]))
print(bubble_sort_basic([3, 3, 1]), bubble_sort_basic([]), bubble_sort_basic([7]))

nums = [3, 1, 2]
result = bubble_sort_early_exit(nums)
print(nums, result is nums)
```

<!-- output -->
```text
[1, 2, 4, 5, 8] [1, 2, 4, 5, 8]
[1, 3, 3] [] [7]
[1, 2, 3] True
```
<!-- /output -->

</details>

---

## 7.4 選擇排序【常考】

<!-- solution: ch07_04_selection_sort -->

> 練習：[`practice/ch07_04_selection_sort.py`](practice/ch07_04_selection_sort.py) · 自我檢查：`python3 scripts/check.py ch07_04`

### 題目

不用 `sorted()` 和 `list.sort()`，把 `nums` 由小到大排好。

| 輸入 | 輸出 |
|---|---|
| `[64, 25, 12, 22, 11]` | `[11, 12, 22, 25, 64]` |
| `[2, 1, 2]` | `[1, 2, 2]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**解法一（直覺）：每次挑出最小值放進新的 list**（O(n²) 時間、O(n) 空間）

```python
def selection_sort_new_list(nums):
    rest = nums[:]
    result = []
    while rest:
        smallest = rest[0]
        for x in rest:
            if x < smallest:
                smallest = x
        rest.remove(smallest)
        result.append(smallest)
    return result
```

**解法二：原地交換**（O(n²) 時間、O(1) 空間）

```python
def selection_sort_in_place(nums):
    n = len(nums)
    for i in range(n - 1):
        min_i = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_i]:
                min_i = j
        nums[i], nums[min_i] = nums[min_i], nums[i]
    return nums
```

```python
nums = [64, 25, 12, 22, 11]
print(selection_sort_new_list(nums), nums)
print(selection_sort_in_place(nums), nums)
print(selection_sort_in_place([2, 1, 2]), selection_sort_new_list([]))
```

<!-- output -->
```text
[11, 12, 22, 25, 64] [64, 25, 12, 22, 11]
[11, 12, 22, 25, 64] [11, 12, 22, 25, 64]
[1, 2, 2] []
```
<!-- /output -->

</details>

---

## 7.5 插入排序【常考】

<!-- solution: ch07_05_insertion_sort -->

> 練習：[`practice/ch07_05_insertion_sort.py`](practice/ch07_05_insertion_sort.py) · 自我檢查：`python3 scripts/check.py ch07_05`

### 題目

不用 `sorted()` 和 `list.sort()`，用插入排序把 `nums` 由小到大排好。原地修改 `nums`，並回傳同一個 list。

| 輸入 | 輸出 |
|---|---|
| `[5, 2, 4, 6, 1, 3]` | `[1, 2, 3, 4, 5, 6]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**解法一（直覺）：一路往左交換**（最壞 O(n²)、已排好 O(n) 時間、O(1) 空間）

```python
def insertion_sort_swap(nums):
    for i in range(1, len(nums)):
        j = i
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j -= 1
    return nums
```

**解法二：先拿起來，大的往右挪，最後放進空位**（面試的主解；最壞 O(n²)、已排好 O(n) 時間、O(1) 空間）

```python
def insertion_sort_shift(nums):
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return nums
```

```python
print(insertion_sort_swap([5, 2, 4, 6, 1, 3]), insertion_sort_shift([5, 2, 4, 6, 1, 3]))
print(insertion_sort_shift([3, 3, 1]), insertion_sort_shift([]), insertion_sort_shift([7]))

nums = [3, 1, 2]
result = insertion_sort_shift(nums)
print(nums, result is nums)
```

<!-- output -->
```text
[1, 2, 3, 4, 5, 6] [1, 2, 3, 4, 5, 6]
[1, 3, 3] [] [7]
[1, 2, 3] True
```
<!-- /output -->

</details>

---

## 7.6 合併區間【常考】

<!-- solution: ch07_06_merge_intervals -->

> 練習：[`practice/ch07_06_merge_intervals.py`](practice/ch07_06_merge_intervals.py) · 自我檢查：`python3 scripts/check.py ch07_06`

### 題目

`intervals` 是一串 `[start, end]`，把有重疊的區間合併，回傳合併後、照起點排好的新 list。只碰到邊的（`[1, 4]` 和 `[4, 5]`）也算重疊。（LeetCode 56）

| 輸入 | 輸出 |
|---|---|
| `[[1, 3], [2, 6], [8, 10], [15, 18]]` | `[[1, 6], [8, 10], [15, 18]]` |
| `[[1, 4], [4, 5]]` | `[[1, 5]]` |
| `[[1, 4], [2, 3]]` | `[[1, 4]]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**解法：照起點排序，走一次**（O(n log n) 時間、O(n) 空間）

```python
def merge_intervals(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result
```

```python
print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
print(merge_intervals([[1, 4], [4, 5]]), merge_intervals([[1, 4], [2, 3]]), merge_intervals([]))
print(merge_intervals([[8, 10], [1, 3], [2, 6]]))
```

<!-- output -->
```text
[[1, 6], [8, 10], [15, 18]]
[[1, 5]] [[1, 4]] []
[[1, 6], [8, 10]]
```
<!-- /output -->

</details>

---

## 7.7 會議室【常考】

<!-- solution: ch07_07_meeting_rooms -->

> 練習：[`practice/ch07_07_meeting_rooms.py`](practice/ch07_07_meeting_rooms.py) · 自我檢查：`python3 scripts/check.py ch07_07`

### 題目

`meetings` 是一串 `[start, end]`，會議在 `end` 那一刻結束，所以 `[1, 5]` 和 `[5, 10]` 不衝突。

1. `can_attend_all`：一個人能不能參加全部的會議？（LeetCode 252）
2. `min_meeting_rooms`：最少要幾間會議室，才排得下全部的會議？（LeetCode 253）

| 輸入 | 能全參加嗎 | 最少幾間 |
|---|---|---|
| `[[0, 30], [5, 10], [15, 20]]` | `False` | `2` |
| `[[7, 10], [2, 4]]` | `True` | `1` |
| `[]` | `True` | `0` |

<details>
<summary>解法</summary>

**會議室 I：照開始時間排序，檢查相鄰兩場**（O(n log n) 時間、O(n) 空間）

```python
def can_attend_all(meetings):
    meetings = sorted(meetings)
    for i in range(1, len(meetings)):
        if meetings[i][0] < meetings[i - 1][1]:
            return False
    return True
```

**會議室 II，解法一：開始、結束時間各自排序**（面試的主解；O(n log n) 時間、O(n) 空間）

```python
def min_meeting_rooms(meetings):
    starts = sorted(m[0] for m in meetings)
    ends = sorted(m[1] for m in meetings)
    rooms = 0
    j = 0
    for s in starts:
        if s >= ends[j]:
            j += 1
        else:
            rooms += 1
    return rooms
```

**會議室 II，解法二：heap 放每間會議室的結束時間**（O(n log n) 時間、O(n) 空間）

```python
import heapq

def min_meeting_rooms_heap(meetings):
    heap = []
    for start, end in sorted(meetings):
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)
```

```python
for meetings in ([[0, 30], [5, 10], [15, 20]], [[7, 10], [2, 4]], [], [[1, 5], [5, 10]], [[1, 10], [2, 9], [3, 8]]):
    print(meetings, can_attend_all(meetings), min_meeting_rooms(meetings), min_meeting_rooms_heap(meetings))
```

<!-- output -->
```text
[[0, 30], [5, 10], [15, 20]] False 2 2
[[7, 10], [2, 4]] True 1 1
[] True 0 0
[[1, 5], [5, 10]] True 1 1
[[1, 10], [2, 9], [3, 8]] False 3 3
```
<!-- /output -->

</details>

---

## 7.8 合併排序與快速排序【加分】

<!-- solution: ch07_08_merge_sort -->

> 練習：[`practice/ch07_08_merge_sort.py`](practice/ch07_08_merge_sort.py) · 自我檢查：`python3 scripts/check.py ch07_08`

### 題目

不用 `sorted()` 和 `list.sort()`，回傳由小到大排好的**新 list**，不改到 `nums`。平均時間要 O(n log n)。

| 輸入 | 輸出 |
|---|---|
| `[38, 27, 43, 3, 9, 82, 10]` | `[3, 9, 10, 27, 38, 43, 82]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

入門面試很少要你在白板上寫這兩個，比較常見的是被追問「有沒有比 O(n²) 更快的排序？」。講得出做法和複雜度就及格，寫得出來是加分。

<details>
<summary>解法</summary>

**合併兩個排好的 list**（O(m + n) 時間、O(m + n) 空間）

```python
def merge(a, b):
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result
```

**解法一：合併排序**（面試的主解；O(n log n) 時間、O(n) 空間）

```python
def merge_sort(nums):
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    return merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))
```

**解法二：快速排序**（平均 O(n log n)、最壞 O(n²) 時間、O(n) 空間）

```python
def quick_sort(nums):
    if len(nums) <= 1:
        return nums[:]
    pivot = nums[len(nums) // 2]
    smaller = [x for x in nums if x < pivot]
    equal = [x for x in nums if x == pivot]
    larger = [x for x in nums if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)
```

```python
nums = [38, 27, 43, 3, 9, 82, 10]
print(merge_sort(nums))
print(quick_sort(nums))
print(nums)
print(merge_sort([3, 3, 1]), quick_sort([]), merge_sort([7]))
```

<!-- output -->
```text
[3, 9, 10, 27, 38, 43, 82]
[3, 9, 10, 27, 38, 43, 82]
[38, 27, 43, 3, 9, 82, 10]
[1, 3, 3] [] [7]
```
<!-- /output -->

</details>
