# 第 7 章 搜尋與排序【常考】

> **一句話重點**：沒排序就只能從頭一個一個找（O(n)）；排好序就能每次砍一半（二分搜尋，O(log n)），但邊界要一致：閉區間 `[lo, hi]` 配 `while lo <= hi`、`lo = mid + 1`、`hi = mid - 1`。手寫排序最常考 O(n²) 的氣泡、選擇、插入排序；O(n log n) 的合併排序和快速排序，講得出做法和複雜度就及格，寫得出來是加分。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 7.1 | [線性搜尋](#71-線性搜尋常考) | 【常考】 | 從頭比到尾，找到就 `return i`；`return -1` 放在迴圈外面 |
| 7.2 | [二分搜尋](#72-二分搜尋常考) | 【常考】 | 已排序才能用；閉區間 `[lo, hi]`、`while lo <= hi`、更新時一定要 `±1` |
| 7.3 | [氣泡排序](#73-氣泡排序常考) | 【常考】 | 相鄰兩個比較，大的往後換；每一輪把最大的推到最後；整輪沒交換就提早結束 |
| 7.4 | [選擇排序](#74-選擇排序常考) | 【常考】 | 每一輪找出剩下的最小值，換到最前面；記 index 不是記值 |
| 7.5 | [插入排序](#75-插入排序常考) | 【常考】 | 左邊永遠排好；拿起 `nums[i]`，比它大的往右挪一格，再放進空位；幾乎排好時接近 O(n) |
| 7.6 | [合併排序與快速排序](#76-合併排序與快速排序加分) | 【加分】 | 合併排序切兩半、各自排好、用 5.5 的雙指標合併，一定 O(n log n)；快排挑基準值分三堆，最壞 O(n²) |
| 7.7 | [合併區間](#77-合併區間常考) | 【常考】 | 照起點排序，走一次；起點 `<=` 結果最後一段的終點就合併，終點取比較大的 |
| 7.8 | [會議室](#78-會議室常考) | 【常考】 | 能不能全參加：排序後看相鄰兩場；最少幾間：開始、結束時間分開排序，或用 heap 記每間什麼時候空出來 |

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

### 解法

**用內建**

```python
def linear_search_builtin(nums, target):
    if target in nums:
        return nums.index(target)
    return -1
```

**不用內建：從頭一個一個比**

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

<details>
<summary>容易看錯的地方</summary>

- 有重複時要回傳**第一個**，所以找到就立刻 `return`，不能繼續往後找。
- 回傳的是 **index**，不是 True / False，也不是那個值。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 找不到要回傳什麼？-1、None 還是丟錯誤？ | 三種都有人用，寫法不同 | -1 |
| 有重複時回傳哪一個？ | 第一個、最後一個、全部，寫法不同 | 第一個 |
| 可以用 `in`、`index()` 嗎？ | 這題本身就是在考它們底層怎麼做 | 兩種都寫 |
| `nums` 有排序嗎？ | 有排序的話可以用二分搜尋（7.2） | 沒排序 |

</details>

<details>
<summary>規律與做法</summary>

- 用 `enumerate` 同時拿到 index 和值，從頭走到尾。
- 一找到就 `return i`（這樣自然是第一個）。
- 迴圈整個跑完都沒找到，才在迴圈**外面** `return -1`。
- 用內建的話：`nums.index(target)` 找不到會丟 `ValueError`，所以要先用 `in` 檢查。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 用內建（`in` + `index()`） | O(n)（最壞要掃兩次，還是 O(n)） | O(1) |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「最壞情況要把 n 個都比過一次，時間 O(n)；只用了幾個變數，空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：把 `return -1` 寫在迴圈裡面的 `else`**

```python
def linear_search_else_return(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i
        else:
            return -1
    return -1

print(linear_search_else_return([4, 2, 7, 2], 2), linear_search_loop([4, 2, 7, 2], 2))
```

<!-- output -->
```text
-1 1
```
<!-- /output -->

第一個不是 2，就直接回傳 -1 了，等於只比了第一個。**「找不到」要看完全部才能下結論**。

**錯誤 2：直接用 `index()`，沒有先檢查**

<!-- verify: error ValueError -->

```python
nums = [4, 2, 7, 2]
print(nums.index(2))
print(nums.index(5))
```

<!-- output -->
```text
1
ValueError: 5 is not in list
```
<!-- /output -->

**錯誤 3：忘了最後的 `return -1`**

```python
def linear_search_no_default(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i

print(linear_search_no_default([4, 2, 7, 2], 5))
```

<!-- output -->
```text
None
```
<!-- /output -->

函式跑到結尾沒有 `return`，會回傳 `None`。呼叫的人如果拿 `-1` 去判斷，就會出錯。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：要回傳所有出現的位置？**

不要找到就停，改成全部收集起來：

```python
def find_all(nums, target):
    result = []
    for i, x in enumerate(nums):
        if x == target:
            result.append(i)
    return result

print(find_all([4, 2, 7, 2], 2), find_all([4, 2, 7, 2], 5))
```

<!-- output -->
```text
[1, 3] []
```
<!-- /output -->

**追問 2：要回傳最後一次出現的位置？**

從尾巴往前找，第一個找到的就是最後一次出現的：

```python
def find_last(nums, target):
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] == target:
            return i
    return -1

print(find_last([4, 2, 7, 2], 2), find_last([4, 2, 7, 2], 5))
```

<!-- output -->
```text
3 -1
```
<!-- /output -->

`range(len(nums) - 1, -1, -1)` 是從最後一個 index 倒數到 0（終點 -1 不包含）。

**追問 3：如果 `nums` 已經排好序，可以更快嗎？**

可以，用[二分搜尋](#72-二分搜尋常考)，每次看中間、排除一半，時間 O(log n)。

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

### 解法

**用內建：`bisect_left`**

```python
from bisect import bisect_left


def binary_search_builtin(nums, target):
    i = bisect_left(nums, target)
    if i < len(nums) and nums[i] == target:
        return i
    return -1
```

**解法一：迴圈（閉區間）**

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

**解法二：遞迴**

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

<details>
<summary>容易看錯的地方</summary>

- **一定要已經排序**才能用二分搜尋。沒排序的話答案會錯，而且不會報錯（見常見錯誤 4）。
- 回傳的是 index。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 是遞增還是遞減？ | 方向反了，`lo`、`hi` 的更新要對調 | 遞增 |
| 有重複的數字嗎？要回傳哪一個？ | 有重複時，普通版本回傳的不一定是第一個（追問 1） | 沒有重複 |
| 找不到回傳什麼？ | 有時候要回傳「應該插入的位置」（追問 2） | -1 |
| 可以用 `bisect` 嗎？ | 內建一行就好 | 兩種都寫 |

</details>

<details>
<summary>規律與做法</summary>

搜尋範圍用**閉區間 `[lo, hi]`**（兩端都包含），三個地方要一致：

| 地方 | 寫法 | 為什麼 |
|---|---|---|
| 一開始 | `lo, hi = 0, len(nums) - 1` | `hi` 是最後一個**可以看的** index |
| 迴圈條件 | `while lo <= hi` | `lo == hi` 時範圍裡還有一格，還要看 |
| 縮小範圍 | `lo = mid + 1`、`hi = mid - 1` | `mid` 已經看過了，一定要排除，範圍才會變小 |

只要每一圈範圍都至少少一格，迴圈就一定會結束。**卡住（無窮迴圈）幾乎都是因為更新時少了 `±1`**，`mid` 沒被排除，範圍沒變小。

**用內建：`bisect_left`**

`bisect_left` 回傳「`target` 應該插入的位置」，不管 `target` 在不在裡面，所以要再確認那一格真的是 `target`；插入位置可能是 `len(nums)`，要先檢查 `i < len(nums)`。

**解法二：遞迴**

`hi=None` 讓呼叫的人只要傳 `nums` 和 `target`，第一次進來才算 `len(nums) - 1`。終止條件 `lo > hi` 對應迴圈版的 `while lo <= hi` 不成立。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `bisect_left` | O(log n) | O(1) |
| 迴圈 | O(log n) | O(1) |
| 遞迴 | O(log n) | O(log n)（遞迴深度） |

**一句話怎麼講**：「每一圈把搜尋範圍砍一半，n 砍到剩 1 只要 log n 次，所以時間 O(log n)；迴圈版只用 lo、hi、mid 三個變數，空間 O(1)。」

前提是 `nums` 已經排好；如果要先排序，排序本身是 O(n log n)，只找一次的話不如直接線性搜尋。

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：`lo = mid`，沒有 `+ 1`（無窮迴圈）**

<!-- verify: skip 無窮迴圈：lo 卡在 4 不動 -->

```python
def binary_search_stuck(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid
        else:
            hi = mid - 1
    return -1

print(binary_search_stuck([1, 3, 5, 7, 9, 11], 10))
```

這段會永遠跑不完。把同一段程式加上「每圈印出 `lo`、`hi`、`mid`」和「最多跑 6 圈」，實際看它卡在哪：

```python
def binary_search_stuck_demo(nums, target, max_rounds):
    lo, hi = 0, len(nums) - 1
    rounds = 0
    while lo <= hi and rounds < max_rounds:
        rounds += 1
        mid = (lo + hi) // 2
        print("lo =", lo, "hi =", hi, "mid =", mid, "nums[mid] =", nums[mid])
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid
        else:
            hi = mid - 1
    return "跑了 " + str(rounds) + " 圈還沒結束"

print(binary_search_stuck_demo([1, 3, 5, 7, 9, 11], 10, 6))
```

<!-- output -->
```text
lo = 0 hi = 5 mid = 2 nums[mid] = 5
lo = 2 hi = 5 mid = 3 nums[mid] = 7
lo = 3 hi = 5 mid = 4 nums[mid] = 9
lo = 4 hi = 5 mid = 4 nums[mid] = 9
lo = 4 hi = 5 mid = 4 nums[mid] = 9
lo = 4 hi = 5 mid = 4 nums[mid] = 9
跑了 6 圈還沒結束
```
<!-- /output -->

範圍縮到 `lo = 4`、`hi = 5` 之後，`mid` 算出來是 4，9 比 10 小，於是 `lo = mid` 又是 4，範圍完全沒變，從此每一圈都一樣。**`mid` 已經看過了就要排除**：`lo = mid + 1`。

**錯誤 2：閉區間卻寫 `while lo < hi`（漏掉最後一格）**

```python
def binary_search_lt(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(binary_search_lt([1, 3, 5], 5), binary_search_loop([1, 3, 5], 5))
print(binary_search_lt([5], 5), binary_search_loop([5], 5))
```

<!-- output -->
```text
-1 2
-1 0
```
<!-- /output -->

`lo == hi` 時範圍裡還有一格，`lo < hi` 卻已經不成立，那一格沒被看到。不會報錯，只是答案錯，所以測試一定要有「只有一個元素」和「target 在最後一格」的情況。

**錯誤 3：用 `/` 算 `mid`**

<!-- verify: error TypeError -->

```python
def binary_search_float_mid(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) / 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(binary_search_float_mid([1, 3, 5, 7, 9, 11], 7))
```

<!-- output -->
```text
TypeError: list indices must be integers or slices, not float
```
<!-- /output -->

`/` 一定回傳 float（`5 / 2` 是 2.5），list 的 index 只能是整數，要用 `//`。

**錯誤 4：輸入沒有排序**

```python
print(binary_search_loop([5, 1, 9, 3], 3), [5, 1, 9, 3].index(3))
```

<!-- output -->
```text
-1 3
```
<!-- /output -->

3 明明在 index 3，二分搜尋卻回傳 -1：它看到中間的 1 比 3 小，就把左半邊丟掉了，可是沒排序時「左邊都比較小」根本不成立。**用之前先確認已排序**。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：有重複的數字，要回傳第一次出現的位置？**

找到之後不要馬上回傳，先記下來，再往**左半邊**繼續找有沒有更前面的：

```python
def find_first(nums, target):
    lo, hi = 0, len(nums) - 1
    answer = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            answer = mid
            hi = mid - 1
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return answer

nums = [1, 2, 2, 2, 3]
print(find_first(nums, 2), binary_search_loop(nums, 2), find_first(nums, 4))
```

<!-- output -->
```text
1 2 -1
```
<!-- /output -->

普通版本第一次看到 2 就回傳了，不一定是第一個。內建的 `bisect_left` 本來就是回傳最左邊的位置。

**追問 2：找不到時，要回傳它應該插入的位置？**（LeetCode 35）

迴圈結束時 `lo` 剛好就是插入位置（所有比 `target` 小的都在 `lo` 左邊）：

```python
def search_insert(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo

nums = [1, 3, 5, 6]
print(search_insert(nums, 5), search_insert(nums, 2), search_insert(nums, 7), search_insert(nums, 0))
```

<!-- output -->
```text
2 1 4 0
```
<!-- /output -->

**追問 3：為什麼有人寫 `mid = lo + (hi - lo) // 2`？**

在 Java、C++ 這類整數有上限的語言，`lo + hi` 可能超過上限（溢位）變成負數。`lo + (hi - lo) // 2` 算出來一樣，但不會溢位。Python 的 int 沒有上限，所以 `(lo + hi) // 2` 沒問題；面試時順口提一句，表示你知道這件事。

**追問 4：另一種寫法「半開區間」`[lo, hi)` 怎麼寫？**

`hi` 指向「最後一個可以看的 index 的下一格」，三個地方一起改：

```python
def binary_search_half_open(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return -1

nums = [1, 3, 5, 7, 9, 11]
print([binary_search_half_open(nums, x) for x in (1, 7, 11, 4, 12)])
```

<!-- output -->
```text
[0, 3, 5, -1, -1]
```
<!-- /output -->

| | 閉區間 `[lo, hi]` | 半開區間 `[lo, hi)` |
|---|---|---|
| 一開始的 `hi` | `len(nums) - 1` | `len(nums)` |
| 迴圈條件 | `lo <= hi` | `lo < hi` |
| 往左縮 | `hi = mid - 1` | `hi = mid` |

兩種都對，**混著用才會錯**（錯誤 2 就是閉區間配上半開區間的條件）。面試挑一種寫熟就好。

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

### 解法

**解法一：基本版**

```python
def bubble_sort_basic(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums
```

**解法二：整輪沒交換就提早結束**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 原地修改，還是回傳新的 list？ | 原地修改就不能先複製；回傳新的就不能動到輸入 | 原地修改，順便回傳 |
| 由小到大還是由大到小？ | 只差比較的方向 | 由小到大 |
| 可以用 `sorted()` 嗎？ | 可以的話一行解決，通常這題就是不行 | 不行，但會提一下 |
| 會有重複、負數、空 list 嗎？ | 測試要涵蓋 | 都可能 |

</details>

<details>
<summary>規律與做法</summary>

- 外層 `i` 是第幾輪，**n 個數字最多要 n - 1 輪**（每輪至少固定一個，最後剩一個不用排）。
- 內層 `j` 比較 `nums[j]` 和 `nums[j + 1]`。第 i 輪開始時，最後 i 個已經排好，所以 `j` 只要走到 `n - 2 - i`：`range(n - 1 - i)`。
- 交換用 `nums[j], nums[j + 1] = nums[j + 1], nums[j]`，一行完成。
- 改進：用 `swapped` 記錄這一輪有沒有交換過；一整輪都沒換，代表已經排好，直接 `break`。

`sorted(nums)` 是內建的寫法（回傳新的 list），`nums.sort()` 是原地排序；這題考的是不用它們。

**解法二：整輪沒交換就提早結束**

最後一行：原地修改，回傳的就是原本那個 list（`result is nums` 是 True）。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 最壞 / 平均時間 | 最好時間（已排好） | 空間 |
|---|---|---|---|
| 解法一 | O(n²) | O(n²)（照樣跑完每一輪） | O(1) |
| 解法二 | O(n²) | O(n)（一輪就停） | O(1) |

**一句話怎麼講**：「兩層迴圈，比較次數大約是 n 平方除以二，所以是 O(n²)；原地交換，空間 O(1)。加上提早結束的話，已經排好的輸入只要掃一輪，最好情況是 O(n)。」

氣泡排序是**穩定的**：只有左邊「嚴格大於」右邊才交換，相等的兩個不會互換位置。

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：內層跑到 `range(n)`**

<!-- verify: error IndexError -->

```python
def bubble_sort_out_of_range(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

print(bubble_sort_out_of_range([3, 1, 2]))
```

<!-- output -->
```text
IndexError: list index out of range
```
<!-- /output -->

`j` 跑到最後一個 index 時，`nums[j + 1]` 超出範圍。內層比的是一對一對，n 個數字只有 n - 1 對。

**錯誤 2：交換拆成兩行**

```python
def bubble_sort_bad_swap(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j] = nums[j + 1]
                nums[j + 1] = nums[j]
    return nums

print(bubble_sort_bad_swap([3, 1, 2]))
```

<!-- output -->
```text
[1, 1, 2]
```
<!-- /output -->

第一行把 `nums[j]` 蓋掉之後，原本的值就不見了，第二行只是把同一個值抄回去，數字被複製、另一個消失。用 `a, b = b, a` 同時交換，或先用暫存變數 `temp`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：改成由大到小？**

只要把比較反過來：左邊比較**小**就交換。

```python
def bubble_sort_desc(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if nums[j] < nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

print(bubble_sort_desc([5, 1, 4, 2, 8]))
```

<!-- output -->
```text
[8, 5, 4, 2, 1]
```
<!-- /output -->

**追問 2：為什麼內層是 `range(n - 1 - i)`，寫 `range(n - 1)` 會錯嗎？**

不會錯，只是多做白工：第 i 輪開始時最後 i 個已經是最大的而且排好了，再比也不會交換。寫 `range(n - 1)` 結果一樣，但每一輪都比滿 n - 1 次。

```python
def bubble_sort_no_shrink(nums):
    n = len(nums)
    for i in range(n - 1):
        for j in range(n - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
    return nums

print(bubble_sort_no_shrink([5, 1, 4, 2, 8]))
```

<!-- output -->
```text
[1, 2, 4, 5, 8]
```
<!-- /output -->

**追問 3：實務上會用氣泡排序嗎？**

幾乎不會。O(n²) 在資料一多就很慢，Python 內建的 `sorted()` / `list.sort()` 是 Timsort，O(n log n)，而且對「幾乎排好」的資料特別快。面試考氣泡排序是看你能不能把雙層迴圈和交換寫對；更快的排序見 [7.6](#76-合併排序與快速排序加分)。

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

### 解法

**解法一（直覺）：每次挑出最小值放進新的 list**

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

**解法二：原地交換**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以開一個新的 list 嗎？還是要原地排序？ | 決定用哪一種寫法；新 list 版不能改到輸入 | 兩種都寫 |
| 可以用 `min()` 嗎？ | 不行的話要自己用迴圈找最小值 | 不行 |
| 會有重複的數字嗎？ | 重複時要確認不會漏掉或多放 | 會 |

</details>

<details>
<summary>規律與做法</summary>

- **直覺版**：複製一份，每次找出最小值，從複製的那份移掉、放進答案。不動到輸入，但每次 `remove` 也要 O(n)。
- **原地版**：外層 `i` 是「這一輪要填的位置」。內層從 `i + 1` 往後找，用 `min_i` 記住**目前最小值的 index**。內層跑完再把 `nums[i]` 和 `nums[min_i]` 交換。
- 記 **index** 而不是記值，因為最後要交換位置，只知道值不知道它在哪裡。

**解法一（直覺）：每次挑出最小值放進新的 list**

`rest = nums[:]` 先複製一份，之後 `remove` 才不會改到呼叫者的 list。`remove` 只會移掉**第一個**等於 `smallest` 的值，所以重複的數字一次只移一個，不會漏。

**解法二：原地交換**

第一行：新 list 版不會改到 `nums`。第二行：原地版改掉了 `nums` 本身。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 額外空間 |
|---|---|---|
| 解法一：新 list | O(n²)（每輪找最小值 O(n)、`remove` 也 O(n)） | O(n)（複製一份） |
| 解法二：原地 | O(n²)（就算已經排好也一樣要找） | O(1) |

**一句話怎麼講**：「每一輪都要掃過剩下的部分找最小值，總共大約 n 平方除以二次比較，時間 O(n²)；原地交換的話空間 O(1)。」

和氣泡排序比：比較次數一樣是 O(n²)，但**交換最多只有 n - 1 次**；缺點是已經排好也不會變快，而且**不穩定**（追問 1）。

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：拿 `nums[i]` 比，不是拿目前最小的比**

```python
def selection_sort_wrong_compare(nums):
    n = len(nums)
    for i in range(n - 1):
        min_i = i
        for j in range(i + 1, n):
            if nums[j] < nums[i]:
                min_i = j
        nums[i], nums[min_i] = nums[min_i], nums[i]
    return nums

print(selection_sort_wrong_compare([3, 1, 2]), selection_sort_in_place([3, 1, 2]))
```

<!-- output -->
```text
[2, 1, 3] [1, 2, 3]
```
<!-- /output -->

`nums[j] < nums[i]` 只是「比第一格小」，最後記到的是**最後一個**比 `nums[i]` 小的，不是最小的。要跟 `nums[min_i]` 比。

**錯誤 2：直覺版忘了複製**

```python
def selection_sort_no_copy(nums):
    rest = nums
    result = []
    while rest:
        smallest = rest[0]
        for x in rest:
            if x < smallest:
                smallest = x
        rest.remove(smallest)
        result.append(smallest)
    return result

nums = [3, 1, 2]
print(selection_sort_no_copy(nums), nums)
```

<!-- output -->
```text
[1, 2, 3] []
```
<!-- /output -->

`rest = nums` 沒有複製，只是讓 `rest` 也指向同一個 list，`remove` 把呼叫者的 `nums` 清空了。要寫 `nums[:]` 或 `list(nums)`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：選擇排序穩定嗎？**

不穩定：長距離交換會把相等的元素換到彼此的後面。用「只比第一個欄位」的版本示範，兩個分數都是 2 的 `a`、`b`：

```python
def selection_sort_by_score(items):
    n = len(items)
    for i in range(n - 1):
        min_i = i
        for j in range(i + 1, n):
            if items[j][0] < items[min_i][0]:
                min_i = j
        items[i], items[min_i] = items[min_i], items[i]
    return items

print(selection_sort_by_score([(2, "a"), (2, "b"), (1, "c")]))
```

<!-- output -->
```text
[(1, 'c'), (2, 'b'), (2, 'a')]
```
<!-- /output -->

原本 `a` 在 `b` 前面，排完變成 `b` 在 `a` 前面：第 0 輪把 `(2, "a")` 和最後的 `(1, "c")` 交換，`a` 被丟到了 `b` 的後面。

**追問 2：氣泡排序和選擇排序差在哪？**

| | 氣泡排序 | 選擇排序 |
|---|---|---|
| 每一輪做什麼 | 相鄰比較、一路交換，把最大的推到最後 | 先找出最小值，最後只交換一次 |
| 交換次數 | 可能很多（O(n²)） | 最多 n - 1 次 |
| 已經排好時 | 加提早結束可以 O(n) | 還是 O(n²) |
| 穩定 | 是 | 否 |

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

### 解法

**解法一（直覺）：一路往左交換**

```python
def insertion_sort_swap(nums):
    for i in range(1, len(nums)):
        j = i
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j -= 1
    return nums
```

**解法二：先拿起來，大的往右挪，最後放進空位**（面試的主解）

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 原地修改，還是回傳新的 list？ | 原地修改就不能先複製；回傳新的就不能動到輸入 | 原地修改，順便回傳 |
| 可以用 `sorted()` 嗎？ | 可以的話一行解決，通常這題就是不行 | 不行，但會提一下 |
| 資料是不是已經幾乎排好？ | 幾乎排好時插入排序接近 O(n)，是選它的理由 | 不知道，兩種情況都講 |
| 會有重複、負數、空 list 嗎？ | 測試要涵蓋 | 都可能 |

</details>

<details>
<summary>規律與做法</summary>

- 像整理手上的撲克牌：**左邊 `nums[0]` 到 `nums[i - 1]` 永遠是排好的**，每一輪拿起下一張 `nums[i]`，往左找到它該在的位置插進去。
- 外層 `i` 從 1 開始（只有一張牌時本來就排好），到 `n - 1`。
- **直覺版**：`nums[i]` 比左邊的鄰居小，就跟它交換，一路往左換，換到左邊不比它大、或已經到最左邊為止。
- **挪位置版**：先把 `nums[i]` 存成 `key`，`j` 從 `i - 1` 往左走，比 `key` 大的都往右挪一格（`nums[j + 1] = nums[j]`），停下來時 `j + 1` 就是空出來的位置，把 `key` 放進去。每挪一格只寫一次，比交換少一半的寫入。
- 條件 `while j >= 0 and nums[j] > key`：用 `>` 不用 `>=`，相等的不會越過彼此，所以是**穩定的**。

**解法二：先拿起來，大的往右挪，最後放進空位**（面試的主解）

最後一行：原地修改，回傳的就是原本那個 list（`result is nums` 是 True）。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 最壞 / 平均時間 | 最好時間（已排好） | 空間 |
|---|---|---|---|
| 解法一：交換 | O(n²) | O(n) | O(1) |
| 解法二：挪位置 | O(n²) | O(n) | O(1) |

**一句話怎麼講**：「最壞的時候每個數字都要往左走到底，比較次數大約 n 平方除以二，所以是 O(n²)；但如果資料已經排好，每個數字只比一次就停，是 O(n)。原地操作，空間 O(1)，而且是穩定的。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：沒先把 `nums[i]` 存起來**

```python
def insertion_sort_no_key(nums):
    for i in range(1, len(nums)):
        j = i - 1
        while j >= 0 and nums[j] > nums[i]:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = nums[i]
    return nums

print(insertion_sort_no_key([5, 2, 4, 6, 1, 3]))
```

<!-- output -->
```text
[5, 5, 5, 6, 6, 6]
```
<!-- /output -->

第一次往右挪的時候，`nums[j + 1]` 就是 `nums[i]`，要插入的那個值被蓋掉了；之後拿來比、拿來放的 `nums[i]` 都已經是別的數字，有的數字被複製、有的消失。要先 `key = nums[i]`。

**錯誤 2：最後放在 `nums[j]`，不是 `nums[j + 1]`**

```python
def insertion_sort_off_by_one(nums):
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j] = key
    return nums

print(insertion_sort_off_by_one([3, 1, 2]))
```

<!-- output -->
```text
[3, 3, 1]
```
<!-- /output -->

迴圈停下來時，`j` 指的是「第一個不比 `key` 大的」（或是 -1），空出來的位置在它右邊的 `j + 1`。放在 `nums[j]` 會蓋掉一個本來排好的數字；`j` 是 -1 時更糟，Python 不會報錯，而是蓋掉最後一個。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：為什麼說插入排序對「幾乎排好」的資料很快？**

每個數字只要往左走到「左邊不比它大」就停。已經排好時每個數字只比一次；完全反過來時每個數字都要走到底。數一下比較次數：

```python
def insertion_sort_count(nums):
    comparisons = 0
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if nums[j] <= key:
                break
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return comparisons

print(insertion_sort_count(list(range(1000))))
print(insertion_sort_count(list(range(1000, 0, -1))))
print(insertion_sort_count([1, 2, 3, 5, 4, 6, 7, 8, 10, 9]))
```

<!-- output -->
```text
999
499500
11
```
<!-- /output -->

1000 個已經排好的數字只比 999 次（O(n)），反過來的要比 499500 次（O(n²)）；只有兩處前後顛倒的 10 個數字，也只多比了兩次。Python 的 Timsort 會用插入排序處理小段的資料，就是看中這一點。

**追問 2：氣泡、選擇、插入三種 O(n²) 排序差在哪？**

| | 氣泡排序（7.3） | 選擇排序（7.4） | 插入排序（7.5） |
|---|---|---|---|
| 每一輪做什麼 | 相鄰比較、一路交換，把最大的推到最後 | 找出剩下的最小值，交換一次放到前面 | 拿起下一個，插進左邊排好的那段 |
| 已經排好時 | 加提早結束可以 O(n) | 還是 O(n²) | O(n) |
| 搬動次數 | 可能很多 | 最多 n - 1 次交換 | 和「前後顛倒的組數」一樣多 |
| 穩定 | 是 | 否 | 是 |

三種都是 O(n²)；真的要挑的話，插入排序在資料少或幾乎排好時最快。

</details>

---

## 7.6 合併排序與快速排序【加分】

<!-- solution: ch07_06_merge_sort -->

> 練習：[`practice/ch07_06_merge_sort.py`](practice/ch07_06_merge_sort.py) · 自我檢查：`python3 scripts/check.py ch07_06`

### 題目

不用 `sorted()` 和 `list.sort()`，回傳由小到大排好的**新 list**，不改到 `nums`。平均時間要 O(n log n)。

| 輸入 | 輸出 |
|---|---|
| `[38, 27, 43, 3, 9, 82, 10]` | `[3, 9, 10, 27, 38, 43, 82]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

入門面試很少要你在白板上寫這兩個，比較常見的是被追問「有沒有比 O(n²) 更快的排序？」。講得出做法和複雜度表就及格，寫得出來是加分。

### 解法

**合併兩個排好的 list**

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

**解法一：合併排序**（面試的主解）

```python
def merge_sort(nums):
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    return merge(merge_sort(nums[:mid]), merge_sort(nums[mid:]))
```

**解法二：快速排序**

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

<details>
<summary>容易看錯的地方</summary>

- 題目要的是 O(n log n)。寫出 7.3–7.5 的 O(n²) 排序，結果雖然對，但不符合要求。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 回傳新的 list，還是原地排序？ | 合併排序本來就要額外的 list；原地的快速排序要另外寫分割（追問 1） | 回傳新的 |
| 可以用遞迴嗎？資料量多大？ | 兩種寫法都是遞迴；快速排序挑錯基準值時遞迴會很深（追問 2） | 可以用遞迴 |
| 需要穩定嗎？ | 相等的元素要不要保持原本的前後順序 | 需要，合併排序是穩定的 |

</details>

<details>
<summary>規律與做法</summary>

- **合併排序**：把 list 從中間切成兩半，兩半各自遞迴排好，再把兩個排好的 list **合併**成一個。合併的做法就是 [5.5 合併兩個已排序的陣列](05-arrays.md#55-合併兩個已排序的陣列常考)的雙指標：每次拿兩邊開頭比較小的那個，一邊拿完就把另一邊剩下的整段接上。
  - 終止條件：剩 0 或 1 個元素時本來就排好，直接回傳一份複製。
  - 每一層合併加起來是 O(n)，一直對半切，切 log n 層就剩一個，所以**不管輸入長怎樣都是 O(n log n)**；代價是合併時需要 O(n) 的額外空間。
- **快速排序**：挑一個數字當**基準值（pivot）**，把資料分成「比它小、跟它一樣、比它大」三堆，小的和大的兩堆各自遞迴排好，三堆接起來就是答案。
  - 平均每一層分堆加起來是 O(n)，大約切 log n 層，所以平均是 O(n log n)。
  - 如果 pivot 每次都剛好挑到最小或最大（例如已經排好的資料又固定挑第一個），每次只分出一個，會退化成 O(n²)（追問 2）。這裡挑中間那個，實務上也常隨機挑。

合併排序的呼叫樹（每一層把 list 切成兩半，回傳排好的那一段）：

<!-- gen: calls(merge_sort([38, 27, 43, 3, 9])) -->

```text
merge_sort([38, 27, 43, 3, 9]) → [3, 9, 27, 38, 43]
├── merge_sort([38, 27]) → [27, 38]
│   ├── merge_sort([38]) → [38]
│   └── merge_sort([27]) → [27]
└── merge_sort([43, 3, 9]) → [3, 9, 43]
    ├── merge_sort([43]) → [43]
    └── merge_sort([3, 9]) → [3, 9]
        ├── merge_sort([3]) → [3]
        └── merge_sort([9]) → [9]

共呼叫 9 次
```

<!-- /gen -->

**合併兩個排好的 list**

跟 5.5 的 `merge_two_pointers` 是同一段程式。`a[i] <= b[j]` 用 `<=`：相等時先拿左邊的，合併排序才會是穩定的。

**解法二：快速排序**

這個寫法好懂，但每一層都建了三個新的 list，額外空間是 O(n)；不開新 list 的原地版本見追問 1。

第三行：兩個都回傳新的 list，`nums` 沒有被改到。

</details>

<details>
<summary>複雜度</summary>

| 排序 | 平均時間 | 最壞時間 | 最好時間 | 額外空間 | 穩定 |
|---|---|---|---|---|---|
| 氣泡排序（7.3，含提早結束） | O(n²) | O(n²) | O(n) | O(1) | 是 |
| 選擇排序（7.4） | O(n²) | O(n²) | O(n²) | O(1) | 否 |
| 插入排序（7.5） | O(n²) | O(n²) | O(n) | O(1) | 是 |
| 合併排序 | O(n log n) | O(n log n) | O(n log n) | O(n) | 是 |
| 快速排序（這裡的三堆寫法） | O(n log n) | O(n²) | O(n log n) | O(n) | 是 |
| 快速排序（原地分割，追問 1） | O(n log n) | O(n²) | O(n log n) | O(log n)（遞迴深度） | 否 |
| Python `sorted()`（Timsort） | O(n log n) | O(n log n) | O(n) | O(n) | 是 |

**一句話怎麼講**：「合併排序是切兩半各自排好再合併，每一層合併 O(n)、總共 log n 層，所以一定是 O(n log n)，但要 O(n) 的額外空間；快速排序是挑基準值分成兩邊再遞迴，平均也是 O(n log n)、實務上通常最快，但基準值一直挑到最大或最小時會退化成 O(n²)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：終止條件只擋空的 list**

<!-- verify: error RecursionError -->

```python
def merge_sort_bad_base(nums):
    if len(nums) == 0:
        return []
    mid = len(nums) // 2
    return merge(merge_sort_bad_base(nums[:mid]), merge_sort_bad_base(nums[mid:]))

print(merge_sort_bad_base([3, 1, 2]))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

只剩一個元素時 `mid` 是 0，`nums[:0]` 是空的、`nums[0:]` 還是原本那一個，問題沒有變小，一直遞迴下去。終止條件要是 `len(nums) <= 1`。

**錯誤 2：快速排序只分「小於」和「大於」兩堆**

```python
def quick_sort_lose_dups(nums):
    if len(nums) <= 1:
        return nums[:]
    pivot = nums[len(nums) // 2]
    smaller = [x for x in nums if x < pivot]
    larger = [x for x in nums if x > pivot]
    return quick_sort_lose_dups(smaller) + [pivot] + quick_sort_lose_dups(larger)

print(quick_sort_lose_dups([3, 1, 3, 2, 3]))
```

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

跟 pivot 一樣大的數字兩堆都沒放，最後只補回一個 pivot，其他重複的 3 都不見了。要多一堆 `equal`，把跟 pivot 一樣大的全部留下來。

**錯誤 3：`mid` 用 `/` 算**

<!-- verify: error TypeError -->

```python
def merge_sort_float_mid(nums):
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) / 2
    return merge(merge_sort_float_mid(nums[:mid]), merge_sort_float_mid(nums[mid:]))

print(merge_sort_float_mid([3, 1, 2]))
```

<!-- output -->
```text
TypeError: slice indices must be integers or None or have an __index__ method
```
<!-- /output -->

`/` 的結果是浮點數（`3 / 2` 是 `1.5`），不能拿來切 list。index 和切片都要用 `//`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：快速排序可以不開新的 list 嗎？**

可以，用原地分割：拿最後一個當 pivot，`i` 左邊放的都是比 pivot 小的；`j` 從左往右掃，遇到比 pivot 小的就換到 `i` 的位置、`i` 往右一格。掃完把 pivot 換到 `i`，它就在最終的位置上，再對左右兩段遞迴。

```python
def quick_sort_in_place(nums, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1
    if lo >= hi:
        return nums
    pivot = nums[hi]
    i = lo
    for j in range(lo, hi):
        if nums[j] < pivot:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
    nums[i], nums[hi] = nums[hi], nums[i]
    quick_sort_in_place(nums, lo, i - 1)
    quick_sort_in_place(nums, i + 1, hi)
    return nums

print(quick_sort_in_place([38, 27, 43, 3, 9, 82, 10]))
```

<!-- output -->
```text
[3, 9, 10, 27, 38, 43, 82]
```
<!-- /output -->

額外空間只剩遞迴的深度，平均 O(log n)；但長距離的交換會打亂相等元素的順序，所以不穩定。

**追問 2：為什麼快速排序最壞會變成 O(n²)？**

pivot 每次都挑到最小的，就只能分出「空的一堆」和「剩下全部」，每一層只少一個，要 n 層，每層又要掃一遍，總共 O(n²)。已經排好的資料又固定挑第一個當 pivot，就是這種情況：

<!-- verify: error RecursionError -->

```python
def quick_sort_first_pivot(nums):
    if len(nums) <= 1:
        return nums[:]
    pivot = nums[0]
    smaller = [x for x in nums[1:] if x < pivot]
    larger = [x for x in nums[1:] if x >= pivot]
    return quick_sort_first_pivot(smaller) + [pivot] + quick_sort_first_pivot(larger)

print(quick_sort_first_pivot([5, 1, 4, 2, 3]))
print(len(quick_sort(list(range(5000)))))
print(len(quick_sort_first_pivot(list(range(5000)))))
```

<!-- output -->
```text
[1, 2, 3, 4, 5]
5000
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

一般的資料沒問題；5000 個排好的數字，挑中間當 pivot 的 `quick_sort` 照樣排完，固定挑第一個的要遞迴 5000 層，還沒排完就超過 Python 的遞迴上限（預設 1000）。挑中間或隨機挑 pivot 就能避開這種情況。

**追問 3：Python 的 `sorted()` 用什麼？什麼是穩定？**

- **`sorted()`**：「Timsort，是合併排序和插入排序的混合，O(n log n)、穩定，對已經部分排好的資料特別快。實務上直接用它，不會自己寫排序。」
- **穩定**：「相等的元素排完之後，前後順序跟原本一樣。例如先依姓名排、再依分數排，穩定排序能保證同分的人還是照姓名順序。」

</details>

---

## 7.7 合併區間【常考】

<!-- solution: ch07_07_merge_intervals -->

> 練習：[`practice/ch07_07_merge_intervals.py`](practice/ch07_07_merge_intervals.py) · 自我檢查：`python3 scripts/check.py ch07_07`

### 題目

`intervals` 是一串 `[start, end]`，把有重疊的區間合併，回傳合併後、照起點排好的新 list。只碰到邊的（`[1, 4]` 和 `[4, 5]`）也算重疊。（LeetCode 56）

| 輸入 | 輸出 |
|---|---|
| `[[1, 3], [2, 6], [8, 10], [15, 18]]` | `[[1, 6], [8, 10], [15, 18]]` |
| `[[1, 4], [4, 5]]` | `[[1, 5]]` |
| `[[1, 4], [2, 3]]` | `[[1, 4]]` |
| `[]` | `[]` |

### 解法

**解法：照起點排序，走一次**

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

<details>
<summary>容易看錯的地方</summary>

- 輸入**不一定照起點排好**，要自己排。
- 後面的區間可能整段被前面的包住（`[1, 4]` 包住 `[2, 3]`），合併後的終點要取比較大的那個，不是直接換成新的終點。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只碰到邊的（`[1, 4]`、`[4, 5]`）要合併嗎？ | 決定用 `<=` 還是 `<` | 要合併（LeetCode 56） |
| 輸入有照起點排好嗎？ | 沒排好要先排序 | 沒有 |
| 可以改輸入的 list 嗎？ | 原地合併會改到呼叫者的資料 | 不改，回傳新的 |
| 空的 list？ | | 回傳 `[]` |

</details>

<details>
<summary>規律與做法</summary>

- 先照起點排序。排好之後，會重疊的區間一定**排在一起**：下一段如果跟目前合併中的這段沒重疊，後面的起點只會更大，也不可能跟它重疊。
- 走一次，手上只要看結果的最後一段 `result[-1]`：
  - 新區間的起點 `<=` 最後一段的終點：重疊，把終點延長成兩個終點比較大的那個。
  - 否則：不重疊，新開一段。
- 最直覺的做法是「一直找有重疊的兩段合併，直到找不到為止」，最壞要比 O(n²) 次；先排序就只要走一次。

**解法：照起點排序，走一次**

- `sorted(intervals)` 排的是 `[start, end]` 這種 list，會先比 `start`，一樣再比 `end`，剛好是要的順序。
- `result.append([start, end])` 放的是新的 list，之後改 `result[-1][1]` 不會改到輸入。

</details>

<details>
<summary>複雜度</summary>

| 步驟 | 時間 | 空間 |
|---|---|---|
| 排序 | O(n log n) | O(n) |
| 走一次合併 | O(n) | O(n)（結果） |

**一句話怎麼講**：「主要成本在排序 O(n log n)；排好之後走一次就合併完，只要看結果的最後一段。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：沒有先排序**

```python
def merge_unsorted(intervals):
    result = []
    for start, end in intervals:
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

print(merge_unsorted([[8, 10], [1, 3], [2, 6]]), merge_intervals([[8, 10], [1, 3], [2, 6]]))
```

<!-- output -->
```text
[[8, 10]] [[1, 6], [8, 10]]
```
<!-- /output -->

`[1, 3]` 的起點 1 小於 `[8, 10]` 的終點 10，被當成重疊，全部併進 `[8, 10]`。只看「起點 <= 終點」，前提是起點已經由小到大。

**錯誤 2：合併時直接換成新的終點**

```python
def merge_no_max(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = end
        else:
            result.append([start, end])
    return result

print(merge_no_max([[1, 4], [2, 3]]), merge_intervals([[1, 4], [2, 3]]))
```

<!-- output -->
```text
[[1, 3]] [[1, 4]]
```
<!-- /output -->

`[2, 3]` 整段在 `[1, 4]` 裡面，終點被改成 3，反而變短了。

**錯誤 3：碰到邊的沒合併**

```python
def merge_strict(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start < result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result

print(merge_strict([[1, 4], [4, 5]]), merge_intervals([[1, 4], [4, 5]]))
```

<!-- output -->
```text
[[1, 4], [4, 5]] [[1, 5]]
```
<!-- /output -->

用 `<` 時，`[1, 4]` 和 `[4, 5]` 被當成不重疊。題目說碰到邊也要合併時，就要用 `<=`；開口先問清楚。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：在一串已經合併好、排好的區間裡插入一個新區間（LeetCode 57）？**

最簡單是加進去再合併一次，O(n log n)：

```python
print(merge_intervals([[1, 3], [6, 9]] + [[2, 5]]))
print(merge_intervals([[1, 2], [3, 5], [6, 7], [8, 10]] + [[4, 8]]))
```

<!-- output -->
```text
[[1, 5], [6, 9]]
[[1, 2], [3, 10]]
```
<!-- /output -->

因為原本已經排好、互不重疊，也可以不排序、走一次 O(n)：先放進所有在新區間左邊的，再把重疊的併成一段，最後放右邊剩下的。

**追問 2：輸入已經照起點排好了呢？**

省掉排序，走一次就好，時間從 O(n log n) 變成 O(n)。程式只要把 `sorted(intervals)` 換成 `intervals`。

</details>

---

## 7.8 會議室【常考】

<!-- solution: ch07_08_meeting_rooms -->

> 練習：[`practice/ch07_08_meeting_rooms.py`](practice/ch07_08_meeting_rooms.py) · 自我檢查：`python3 scripts/check.py ch07_08`

### 題目

`meetings` 是一串 `[start, end]`，會議在 `end` 那一刻結束，所以 `[1, 5]` 和 `[5, 10]` 不衝突。

1. `can_attend_all`：一個人能不能參加全部的會議？（LeetCode 252）
2. `min_meeting_rooms`：最少要幾間會議室，才排得下全部的會議？（LeetCode 253）

| 輸入 | 能全參加嗎 | 最少幾間 |
|---|---|---|
| `[[0, 30], [5, 10], [15, 20]]` | `False` | `2` |
| `[[7, 10], [2, 4]]` | `True` | `1` |
| `[]` | `True` | `0` |

### 解法

**會議室 I：照開始時間排序，檢查相鄰兩場**

```python
def can_attend_all(meetings):
    meetings = sorted(meetings)
    for i in range(1, len(meetings)):
        if meetings[i][0] < meetings[i - 1][1]:
            return False
    return True
```

**會議室 II，解法一：開始、結束時間各自排序**（面試的主解）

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

**會議室 II，解法二：heap 放每間會議室的結束時間**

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

<details>
<summary>容易看錯的地方</summary>

- 一場剛好在另一場結束的那一刻開始（`[1, 5]`、`[5, 10]`）不算衝突，可以用同一間；比較時要用 `<`、`>=`，邊界寫反就會多算一間（見錯誤 2）。
- 輸入不一定照時間排好。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 一場結束的那一刻，下一場能開始嗎？ | 決定 `<` 還是 `<=` | 可以 |
| 輸入有照時間排好嗎？ | 沒排好要先排序 | 沒有 |
| 要回傳幾間，還是每場排在哪一間？ | 後者要多記房間編號（追問 2） | 幾間 |
| 沒有會議？ | | 能全參加；0 間 |

</details>

<details>
<summary>規律與做法</summary>

- **會議室 I** 跟 7.7 合併區間同一招：照開始時間排序後，只要有相鄰兩場重疊（下一場開始 < 這一場結束），就不可能全參加。
- **會議室 II** 要的是「同一時間最多有幾場在開」。
  - 解法一：把開始時間和結束時間**分開**排序，照開始時間一場一場看。`ends[j]` 是目前最早會結束的那一場：這場開始時它已經結束（`s >= ends[j]`），就用它空出來的那間，`j` 往後一格；還沒結束就只能再開一間。
  - 解法二：heap 裡放「每間會議室什麼時候空出來」。照開始時間看每一場，heap 最小的那個（最早空出來的那間）已經空了就拿來用，換成這場的結束時間；不然就多開一間。最後 heap 有幾個，就是幾間。

**會議室 II，解法一：開始、結束時間各自排序**（面試的主解）

`rooms` 只會增加不會減少：有房間空出來時沿用它，房間數不變；它記的就是開過最多的房間數。

**會議室 II，解法二：heap 放每間會議室的結束時間**

`heapq.heapreplace(heap, end)` 是「拿掉最小的，再放進 `end`」，比先 `heappop` 再 `heappush` 少調整一次。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 會議室 I | O(n log n)（排序） | O(n) |
| 會議室 II，各自排序 | O(n log n) | O(n) |
| 會議室 II，heap | O(n log n)（排序 + 每場一次 heap 操作） | O(n) |

**一句話怎麼講**：「都是先排序 O(n log n)，再走一次；開始和結束分開排的寫法只用兩個指標，heap 的寫法每場多一次 O(log n) 的 heap 操作。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：會議室 I 沒先排序**

```python
def can_attend_unsorted(meetings):
    for i in range(1, len(meetings)):
        if meetings[i][0] < meetings[i - 1][1]:
            return False
    return True

print(can_attend_unsorted([[5, 10], [0, 3]]), can_attend_all([[5, 10], [0, 3]]))
```

<!-- output -->
```text
False True
```
<!-- /output -->

`[0, 3]` 在 `[5, 10]` 之前開完，其實不衝突；沒排序時拿它的開始時間 0 跟前一場的結束時間 10 比，誤判成衝突。

**錯誤 2：結束那一刻開始的會議也多開一間**

```python
def min_rooms_strict(meetings):
    starts = sorted(m[0] for m in meetings)
    ends = sorted(m[1] for m in meetings)
    rooms = 0
    j = 0
    for s in starts:
        if s > ends[j]:
            j += 1
        else:
            rooms += 1
    return rooms

print(min_rooms_strict([[1, 5], [5, 10]]), min_meeting_rooms([[1, 5], [5, 10]]))
```

<!-- output -->
```text
2 1
```
<!-- /output -->

第二場在第一場結束的那一刻開始，可以用同一間；條件寫成 `>` 就多算了一間。

**錯誤 3：heap 版沒照開始時間排序**

```python
def min_rooms_heap_unsorted(meetings):
    heap = []
    for start, end in meetings:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)

print(min_rooms_heap_unsorted([[5, 10], [0, 3]]), min_meeting_rooms_heap([[5, 10], [0, 3]]))
```

<!-- output -->
```text
2 1
```
<!-- /output -->

先看到 `[5, 10]`，再看 `[0, 3]` 時，heap 裡最早空出來的時間是 10，比 0 晚，就多開了一間；其實 `[0, 3]` 早就開完了。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：還有別的想法嗎？**

把每場會議拆成兩個事件：開始時 +1、結束時 -1。照時間排好後掃過去，加總的最大值就是同時在開的最多場數。同一時間有結束也有開始時，-1 要排在 +1 前面（結束的那一刻就能讓給下一場）：

```python
def min_rooms_sweep(meetings):
    events = []
    for start, end in meetings:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()
    current = 0
    best = 0
    for _, change in events:
        current += change
        best = max(best, current)
    return best

print(min_rooms_sweep([[0, 30], [5, 10], [15, 20]]), min_rooms_sweep([[1, 5], [5, 10]]))
```

<!-- output -->
```text
2 1
```
<!-- /output -->

`(5, -1)` 會排在 `(5, 1)` 前面，因為 tuple 先比時間，時間一樣再比第二個數，-1 比 1 小。

**追問 2：要排出每場會議在哪一間呢？**

用解法二的 heap，裡面放 `(結束時間, 房間編號)`：拿到空出來的房間時沿用它的編號，沒有就開一間新的、編號加 1。每場會議記下拿到的房間編號就好。

</details>
