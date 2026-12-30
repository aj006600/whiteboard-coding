# 第 7 章 搜尋與排序【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 7.1 | [二分搜尋](#71-二分搜尋常考) | 【常考】 |
| 7.2 | [氣泡排序](#72-氣泡排序常考) | 【常考】 |
| 7.3 | [合併區間](#73-合併區間常考) | 【常考】 |

---

## 7.1 二分搜尋【常考】

<!-- solution: ch07_01_binary_search -->

> 練習：[`practice/ch07_01_binary_search.py`](practice/ch07_01_binary_search.py) · 自我檢查：`python3 scripts/check.py ch07_01`

### 題目

`nums` 已經**由小到大排好**，而且沒有重複的數字。找 `target` 的 index，找不到回傳 -1。

| 輸入 | 輸出 |
|---|---|
| `nums = [1, 3, 5, 7, 9, 11], target = 7` | `3` |
| `nums = [1, 3, 5, 7, 9, 11], target = 4` | `-1` |
| `nums = [], target = 1` | `-1` |

<details>
<summary>思路</summary>

- **規律**：已經排好序，就看中間那一格：比 target 小，答案只可能在右半邊，`lo = mid + 1`；比 target 大就 `hi = mid - 1`。每次砍掉一半，O(log n)。
- **閉區間 `[lo, hi]`**：`while lo <= hi`、`lo = mid + 1`、`hi = mid - 1` 三件事要一致；`mid = (lo + hi) // 2`。
- **直覺解**：從頭一個一個比（線性搜尋），O(n)，沒排序也能用；找到就 `return i`，`return -1` 要放在迴圈外面。
- **用內建**：`bisect.bisect_left(nums, target)` 回傳應該插入的位置，還要確認那一格真的是 target。
- **最常見的錯**：`lo = mid` 少了 `+ 1`，範圍縮到兩格時會卡住，變成無窮迴圈；閉區間卻寫 `while lo < hi`，會漏掉最後一格。

</details>

<details>
<summary>解法</summary>

**解法一：從頭一個一個比（線性搜尋）**（O(n) 時間、O(1) 空間）

```python
def linear_search_loop(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
    return -1

nums = [1, 3, 5, 7, 9, 11]
print(linear_search_loop(nums, 7), linear_search_loop(nums, 4), linear_search_loop([], 1))
```

<!-- output -->
```text
3 -1 -1
```
<!-- /output -->

**解法二：二分搜尋**（O(log n) 時間、O(1) 空間）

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

nums = [1, 3, 5, 7, 9, 11]
print(binary_search_loop(nums, 7), binary_search_loop(nums, 4), binary_search_loop([], 1))
```

<!-- output -->
```text
3 -1 -1
```
<!-- /output -->

</details>

---

## 7.2 氣泡排序【常考】

<!-- solution: ch07_02_bubble_sort -->

> 練習：[`practice/ch07_02_bubble_sort.py`](practice/ch07_02_bubble_sort.py) · 自我檢查：`python3 scripts/check.py ch07_02`

### 題目

不用 `sorted()` 和 `list.sort()`，把 `nums` 由小到大排好。原地修改 `nums`，並回傳同一個 list。

| 輸入 | 輸出 |
|---|---|
| `[5, 1, 4, 2, 8]` | `[1, 2, 4, 5, 8]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

<details>
<summary>思路</summary>

- **規律**：相鄰兩個比，前面比較大就交換，每一輪會把剩下最大的推到最後。n 個數最多 n − 1 輪；第 i 輪時最後 i 個已經排好，內層只要 `range(n - 1 - i)`。
- **提早結束**：用 `swapped` 記這一輪有沒有交換，一整輪都沒換就代表排好了，已經排好的輸入只要 O(n)。
- **被問有沒有更快的**：合併排序（切兩半各自排好再合併）一定是 O(n log n)；Python 的 `sorted()` 用的 Timsort 也是 O(n log n)。
- **最常見的錯**：內層跑到 `range(n)`，`nums[j + 1]` 會超出範圍；交換拆成兩行寫，第一行就把原本的值蓋掉了。

</details>

<details>
<summary>解法</summary>

**解法：整輪沒交換就提早結束**（最壞 O(n²)、已排好 O(n) 時間、O(1) 空間）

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

print(bubble_sort_early_exit([5, 1, 4, 2, 8]), bubble_sort_early_exit([3, 3, 1]), bubble_sort_early_exit([]))
```

<!-- output -->
```text
[1, 2, 4, 5, 8] [1, 3, 3] []
```
<!-- /output -->

</details>

---

## 7.3 合併區間【常考】

<!-- solution: ch07_03_merge_intervals -->

> 練習：[`practice/ch07_03_merge_intervals.py`](practice/ch07_03_merge_intervals.py) · 自我檢查：`python3 scripts/check.py ch07_03`

### 題目

`intervals` 是一串 `[start, end]`，把有重疊的區間合併，回傳合併後、照起點排好的新 list。只碰到邊的（`[1, 4]` 和 `[4, 5]`）也算重疊。（LeetCode 56）

| 輸入 | 輸出 |
|---|---|
| `[[1, 3], [2, 6], [8, 10], [15, 18]]` | `[[1, 6], [8, 10], [15, 18]]` |
| `[[1, 4], [4, 5]]` | `[[1, 5]]` |
| `[[1, 4], [2, 3]]` | `[[1, 4]]` |
| `[]` | `[]` |

變化題：會議室。`meetings` 是一串 `[start, end]`，會議在 `end` 那一刻結束（`[1, 5]` 和 `[5, 10]` 不衝突），一個人能不能參加全部的會議？（LeetCode 252）

<details>
<summary>思路</summary>

- **規律**：先照起點排序，會重疊的區間就會排在一起。走一次，只看結果的最後一段：新區間的起點 `<=` 最後一段的終點就重疊，終點取兩個比較大的；不然就新開一段。
- **變化題**：能不能參加全部的會議，一樣先照開始時間排序，只要有相鄰兩場重疊（下一場的開始 < 這一場的結束）就不行。
- **最常見的錯**：沒先排序；合併時直接換成新的終點，`[1, 4]` 和 `[2, 3]` 會變成 `[1, 3]`；碰到邊的（`[1, 4]`、`[4, 5]`）要不要合併，先問清楚。

</details>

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

print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]), merge_intervals([[1, 4], [4, 5]]), merge_intervals([[1, 4], [2, 3]]))
```

<!-- output -->
```text
[[1, 6], [8, 10], [15, 18]] [[1, 5]] [[1, 4]]
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：會議室，能不能參加全部的會議**（O(n log n) 時間、O(n) 空間）

```python
def can_attend_all(meetings):
    meetings = sorted(meetings)
    for i in range(1, len(meetings)):
        if meetings[i][0] < meetings[i - 1][1]:
            return False
    return True

print(can_attend_all([[0, 30], [5, 10], [15, 20]]), can_attend_all([[7, 10], [2, 4]]), can_attend_all([[1, 5], [5, 10]]))
```

<!-- output -->
```text
False True True
```
<!-- /output -->

</details>

