# 第 7 章 搜尋與排序【常考】

> **一句話重點**：沒排序就只能從頭一個一個找（O(n)）；排好序就能每次砍一半（二分搜尋，O(log n)），但邊界要一致：閉區間 `[lo, hi]` 配 `while lo <= hi`、`lo = mid + 1`、`hi = mid - 1`。手寫排序只考 O(n²) 的氣泡和選擇排序，快速排序和合併排序講得出概念和複雜度就夠。

這章考的不是背演算法，而是**迴圈邊界有沒有寫對**：

1. 線性搜尋找不到時，`return -1` 要放在迴圈**外面**。
2. 二分搜尋的 `lo`、`hi` 每一圈都要**排除掉剛看過的 `mid`**，不然會卡住。
3. 氣泡排序內層比的是 `j` 和 `j + 1`，所以 `j` 最多只能到倒數第二個。
4. 選擇排序要記的是**最小值的 index**，不是最小值本身，才有辦法交換。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 7.1 | [線性搜尋](#71-線性搜尋常考) | 【常考】 | 從頭比到尾，找到就 `return i`；`return -1` 放在迴圈外面 |
| 7.2 | [二分搜尋](#72-二分搜尋常考) | 【常考】 | 已排序才能用；閉區間 `[lo, hi]`、`while lo <= hi`、更新時一定要 `±1` |
| 7.3 | [氣泡排序](#73-氣泡排序常考) | 【常考】 | 相鄰兩個比較，大的往後換；每一輪把最大的推到最後；整輪沒交換就提早結束 |
| 7.4 | [選擇排序](#74-選擇排序常考) | 【常考】 | 每一輪找出剩下的最小值，換到最前面；記 index 不是記值 |
| 7.5 | [快速排序與合併排序（概念）](#75-快速排序與合併排序概念加分) | 【加分】 | 都是 O(n log n)；快排挑基準值分兩邊，合併排序切兩半再合併 |

---

## 7.1 線性搜尋【常考】

<!-- solution: ch07_01_linear_search -->

> 練習：[`practice/ch07_01_linear_search.py`](practice/ch07_01_linear_search.py) · 自我檢查：`python3 scripts/check.py ch07_01`

### 1. 題目

在 list `nums` 裡找 `target`，回傳它**第一次**出現的 index；找不到回傳 -1。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `nums = [4, 2, 7, 2], target = 2` | `1` | 有兩個 2，回傳第一個 |
| `nums = [4, 2, 7, 2], target = 5` | `-1` | 找不到 |
| `nums = [], target = 1` | `-1` | 空 list |

### 2. 開口先確認

**容易看錯的地方**

- 有重複時要回傳**第一個**，所以找到就立刻 `return`，不能繼續往後找。
- 回傳的是 **index**，不是 True / False，也不是那個值。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 找不到要回傳什麼？-1、None 還是丟錯誤？ | 三種都有人用，寫法不同 | -1 |
| 有重複時回傳哪一個？ | 第一個、最後一個、全部，寫法不同 | 第一個 |
| 可以用 `in`、`index()` 嗎？ | 這題本身就是在考它們底層怎麼做 | 兩種都寫 |
| `nums` 有排序嗎？ | 有排序的話可以用二分搜尋（7.2） | 沒排序 |

### 3. 小數字手算

在 `[4, 2, 7, 2]` 找 2，從 index 0 開始一個一個比：

<!-- gen: table((["i", "nums[i]", "等於 2 嗎？"], [[i, x, x == 2] for i, x in enumerate([4, 2, 7, 2])])) -->

| i | nums[i] | 等於 2 嗎？ |
|---|---|---|
| 0 | 4 | False |
| 1 | 2 | True |
| 2 | 7 | False |
| 3 | 2 | True |

<!-- /gen -->

第一個 True 出現在 i = 1，立刻回傳 1，後面的不用再看。要是比到最後都沒有 True，才回傳 -1，所以 **-1 只能在整個迴圈跑完之後才決定**。

### 4. 規律與做法

- 用 `enumerate` 同時拿到 index 和值，從頭走到尾。
- 一找到就 `return i`（這樣自然是第一個）。
- 迴圈整個跑完都沒找到，才在迴圈**外面** `return -1`。
- 用內建的話：`nums.index(target)` 找不到會丟 `ValueError`，所以要先用 `in` 檢查。

### 5. 程式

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

### 6. 逐行追蹤

`linear_search_loop([4, 2, 7, 2], 2)`：

<!-- gen: trace(linear_search_loop([4, 2, 7, 2], 2), show=["i", "x"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | x |
|---|---|---|---|---|---|
| 1 | 2 | `for i, x in enumerate(nums):` |  | 0 | 4 |
| 2 | 3 | `if x == target:` | False | 0 | 4 |
| 3 | 2 | `for i, x in enumerate(nums):` |  | 1 | 2 |
| 4 | 3 | `if x == target:` | True | 1 | 2 |
| 5 | 4 | `return i` | 1 | 1 | 2 |

<!-- /gen -->

找不到的情況，`linear_search_loop([4, 2], 5)`：迴圈跑完才走到最後一行。

<!-- gen: trace(linear_search_loop([4, 2], 5), show=["i", "x"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | x |
|---|---|---|---|---|---|
| 1 | 2 | `for i, x in enumerate(nums):` |  | 0 | 4 |
| 2 | 3 | `if x == target:` | False | 0 | 4 |
| 3 | 2 | `for i, x in enumerate(nums):` |  | 1 | 2 |
| 4 | 3 | `if x == target:` | False | 1 | 2 |
| 5 | 2 | `for i, x in enumerate(nums):` | 迴圈結束 | 1 | 2 |
| 6 | 5 | `return -1` | -1 | 1 | 2 |

<!-- /gen -->

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 用內建（`in` + `index()`） | O(n)（最壞要掃兩次，還是 O(n)） | O(1) |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「最壞情況要把 n 個都比過一次，時間 O(n)；只用了幾個變數，空間 O(1)。」

### 8. 常見錯誤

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

### 9. 追問與變化題

**追問 1：要回傳所有出現的位置？**

<details>
<summary>答案</summary>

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

</details>

**追問 2：要回傳最後一次出現的位置？**

<details>
<summary>答案</summary>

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

</details>

**追問 3：如果 `nums` 已經排好序，可以更快嗎？**

<details>
<summary>答案</summary>

可以，用[二分搜尋](#72-二分搜尋常考)，每次看中間、排除一半，時間 O(log n)。

</details>

### 10. 開場三句

我先確認一下，找不到要回傳負一，有重複的話回傳第一次出現的位置，而且我可以先寫用內建 index 的版本、再寫不用內建的版本，對嗎？做法是從頭一個一個比，一找到就馬上回傳那個位置，這樣自然就是第一個。要注意回傳負一要放在迴圈跑完之後，因為只有全部看過都沒有，才能說找不到。

---

## 7.2 二分搜尋【常考】

<!-- solution: ch07_02_binary_search -->

> 練習：[`practice/ch07_02_binary_search.py`](practice/ch07_02_binary_search.py) · 自我檢查：`python3 scripts/check.py ch07_02`

### 1. 題目

`nums` 已經**由小到大排好**，而且沒有重複的數字。找 `target` 的 index，找不到回傳 -1。

| 輸入 | 輸出 |
|---|---|
| `nums = [1, 3, 5, 7, 9, 11], target = 7` | `3` |
| `nums = [1, 3, 5, 7, 9, 11], target = 4` | `-1` |
| `nums = [], target = 1` | `-1` |

### 2. 開口先確認

**容易看錯的地方**

- **一定要已經排序**才能用二分搜尋。沒排序的話答案會錯，而且不會報錯（見常見錯誤 4）。
- 回傳的是 index。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 是遞增還是遞減？ | 方向反了，`lo`、`hi` 的更新要對調 | 遞增 |
| 有重複的數字嗎？要回傳哪一個？ | 有重複時，普通版本回傳的不一定是第一個（追問 1） | 沒有重複 |
| 找不到回傳什麼？ | 有時候要回傳「應該插入的位置」（追問 2） | -1 |
| 可以用 `bisect` 嗎？ | 內建一行就好 | 兩種都寫 |

### 3. 小數字手算

在 `[1, 3, 5, 7, 9, 11]`（index 0 到 5）找 7。每一回合看搜尋範圍正中間那一格：

<!-- gen: trace(binary_search_loop([1, 3, 5, 7, 9, 11], 7), show=["lo", "hi", "mid", "nums[mid]"], lines=["mid = (lo + hi) // 2"]) -->

| 步驟 | 行 | 這一行 | 結果 | lo | hi | mid | nums[mid] |
|---|---|---|---|---|---|---|---|
| 1 | 4 | `mid = (lo + hi) // 2` |  | 0 | 5 | 2 | 5 |
| 2 | 4 | `mid = (lo + hi) // 2` |  | 3 | 5 | 4 | 9 |
| 3 | 4 | `mid = (lo + hi) // 2` |  | 3 | 3 | 3 | 7 |

<!-- /gen -->

- 第 1 回合：範圍是 index 0 到 5，中間是 index 2 的 5。5 比 7 小，7 只可能在右邊，範圍縮成 3 到 5。
- 第 2 回合：中間是 index 4 的 9。9 比 7 大，範圍縮成 3 到 3。
- 第 3 回合：中間是 index 3 的 7，找到了。

找 4（不存在）：

<!-- gen: trace(binary_search_loop([1, 3, 5, 7, 9, 11], 4), show=["lo", "hi", "mid", "nums[mid]"], lines=["mid = (lo + hi) // 2", "return -1"]) -->

| 步驟 | 行 | 這一行 | 結果 | lo | hi | mid | nums[mid] |
|---|---|---|---|---|---|---|---|
| 1 | 4 | `mid = (lo + hi) // 2` |  | 0 | 5 | 2 | 5 |
| 2 | 4 | `mid = (lo + hi) // 2` |  | 0 | 1 | 0 | 1 |
| 3 | 4 | `mid = (lo + hi) // 2` |  | 1 | 1 | 1 | 3 |
| 4 | 11 | `return -1` | -1 | 2 | 1 | 1 | 3 |

<!-- /gen -->

範圍一路縮小，最後 `lo` 跑到 `hi` 的右邊（範圍裡一格都不剩），就知道找不到。

每回合砍一半，所以比的次數很少。下表是「找一個比全部都大的數」（最壞情況）時，遞迴版被呼叫的次數（最後一次是發現範圍已經空了）：

<!-- gen: table((["n", "線性搜尋要比幾次", "二分搜尋（遞迴版）呼叫次數"], [[n, n, call_count(binary_search_recursive, list(range(n)), n)] for n in (8, 1000, 1000000)])) -->

| n | 線性搜尋要比幾次 | 二分搜尋（遞迴版）呼叫次數 |
|---|---|---|
| 8 | 8 | 5 |
| 1000 | 1000 | 11 |
| 1000000 | 1000000 | 21 |

<!-- /gen -->

### 4. 規律與做法

搜尋範圍用**閉區間 `[lo, hi]`**（兩端都包含），三個地方要一致：

| 地方 | 寫法 | 為什麼 |
|---|---|---|
| 一開始 | `lo, hi = 0, len(nums) - 1` | `hi` 是最後一個**可以看的** index |
| 迴圈條件 | `while lo <= hi` | `lo == hi` 時範圍裡還有一格，還要看 |
| 縮小範圍 | `lo = mid + 1`、`hi = mid - 1` | `mid` 已經看過了，一定要排除，範圍才會變小 |

只要每一圈範圍都至少少一格，迴圈就一定會結束。**卡住（無窮迴圈）幾乎都是因為更新時少了 `±1`**，`mid` 沒被排除，範圍沒變小。

### 5. 程式

**用內建：`bisect_left`**

```python
from bisect import bisect_left


def binary_search_builtin(nums, target):
    i = bisect_left(nums, target)
    if i < len(nums) and nums[i] == target:
        return i
    return -1
```

`bisect_left` 回傳「`target` 應該插入的位置」，不管 `target` 在不在裡面，所以要再確認那一格真的是 `target`；插入位置可能是 `len(nums)`，要先檢查 `i < len(nums)`。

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

`hi=None` 讓呼叫的人只要傳 `nums` 和 `target`，第一次進來才算 `len(nums) - 1`。終止條件 `lo > hi` 對應迴圈版的 `while lo <= hi` 不成立。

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

### 6. 逐行追蹤

找不到的情況最能看出邊界：`binary_search_loop([1, 3, 5, 7, 9, 11], 4)`。

<!-- gen: trace(binary_search_loop([1, 3, 5, 7, 9, 11], 4), show=["lo", "hi", "mid", "nums[mid]"]) -->

| 步驟 | 行 | 這一行 | 結果 | lo | hi | mid | nums[mid] |
|---|---|---|---|---|---|---|---|
| 1 | 2 | `lo, hi = 0, len(nums) - 1` |  | 0 | 5 |  |  |
| 2 | 3 | `while lo <= hi:` | True | 0 | 5 |  |  |
| 3 | 4 | `mid = (lo + hi) // 2` |  | 0 | 5 | 2 | 5 |
| 4 | 5 | `if nums[mid] == target:` | False | 0 | 5 | 2 | 5 |
| 5 | 7 | `if nums[mid] < target:` | False | 0 | 5 | 2 | 5 |
| 6 | 10 | `hi = mid - 1` |  | 0 | 1 | 2 | 5 |
| 7 | 3 | `while lo <= hi:` | True | 0 | 1 | 2 | 5 |
| 8 | 4 | `mid = (lo + hi) // 2` |  | 0 | 1 | 0 | 1 |
| 9 | 5 | `if nums[mid] == target:` | False | 0 | 1 | 0 | 1 |
| 10 | 7 | `if nums[mid] < target:` | True | 0 | 1 | 0 | 1 |
| 11 | 8 | `lo = mid + 1` |  | 1 | 1 | 0 | 1 |
| 12 | 3 | `while lo <= hi:` | True | 1 | 1 | 0 | 1 |
| 13 | 4 | `mid = (lo + hi) // 2` |  | 1 | 1 | 1 | 3 |
| 14 | 5 | `if nums[mid] == target:` | False | 1 | 1 | 1 | 3 |
| 15 | 7 | `if nums[mid] < target:` | True | 1 | 1 | 1 | 3 |
| 16 | 8 | `lo = mid + 1` |  | 2 | 1 | 1 | 3 |
| 17 | 3 | `while lo <= hi:` | False | 2 | 1 | 1 | 3 |
| 18 | 11 | `return -1` | -1 | 2 | 1 | 1 | 3 |

<!-- /gen -->

最後一圈 `lo` 和 `hi` 都是 1，`lo <= hi` 還成立，所以還會再看一次 index 1；看完 `lo` 變成 2，`lo <= hi` 變成 False，迴圈結束。如果條件寫成 `lo < hi`，這最後一格就會被漏掉（常見錯誤 2）。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| `bisect_left` | O(log n) | O(1) |
| 迴圈 | O(log n) | O(1) |
| 遞迴 | O(log n) | O(log n)（遞迴深度） |

**一句話怎麼講**：「每一圈把搜尋範圍砍一半，n 砍到剩 1 只要 log n 次，所以時間 O(log n)；迴圈版只用 lo、hi、mid 三個變數，空間 O(1)。」

前提是 `nums` 已經排好；如果要先排序，排序本身是 O(n log n)，只找一次的話不如直接線性搜尋。

### 8. 常見錯誤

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

### 9. 追問與變化題

**追問 1：有重複的數字，要回傳第一次出現的位置？**

<details>
<summary>答案</summary>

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

</details>

**追問 2：找不到時，要回傳它應該插入的位置？**（LeetCode 35）

<details>
<summary>答案</summary>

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

</details>

**追問 3：為什麼有人寫 `mid = lo + (hi - lo) // 2`？**

<details>
<summary>答案</summary>

在 Java、C++ 這類整數有上限的語言，`lo + hi` 可能超過上限（溢位）變成負數。`lo + (hi - lo) // 2` 算出來一樣，但不會溢位。Python 的 int 沒有上限，所以 `(lo + hi) // 2` 沒問題；面試時順口提一句，表示你知道這件事。

</details>

**追問 4：另一種寫法「半開區間」`[lo, hi)` 怎麼寫？**

<details>
<summary>答案</summary>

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

### 10. 開場三句

我先確認陣列已經由小到大排好、沒有重複，找不到回傳負一，對嗎？做法是每次看搜尋範圍正中間那一格，比目標小就把左半邊丟掉，比目標大就把右半邊丟掉，所以每一圈砍一半，時間是 O(log n)。我會用閉區間，lo 和 hi 兩端都包含，所以迴圈條件是 lo 小於等於 hi，而且更新時一定要加一或減一，把看過的中間那格排除掉，不然會卡在無窮迴圈。

---

## 7.3 氣泡排序【常考】

<!-- solution: ch07_03_bubble_sort -->

> 練習：[`practice/ch07_03_bubble_sort.py`](practice/ch07_03_bubble_sort.py) · 自我檢查：`python3 scripts/check.py ch07_03`

### 1. 題目

不用 `sorted()` 和 `list.sort()`，把 `nums` 由小到大排好。原地修改 `nums`，並回傳同一個 list。

| 輸入 | 輸出 |
|---|---|
| `[5, 1, 4, 2, 8]` | `[1, 2, 4, 5, 8]` |
| `[3, 3, 1]` | `[1, 3, 3]` |
| `[]` | `[]` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 原地修改，還是回傳新的 list？ | 原地修改就不能先複製；回傳新的就不能動到輸入 | 原地修改，順便回傳 |
| 由小到大還是由大到小？ | 只差比較的方向 | 由小到大 |
| 可以用 `sorted()` 嗎？ | 可以的話一行解決，通常這題就是不行 | 不行，但會提一下 |
| 會有重複、負數、空 list 嗎？ | 測試要涵蓋 | 都可能 |

### 3. 小數字手算

`[5, 1, 4, 2, 8]`。規則：從頭開始，相鄰兩個比，左邊比較大就交換。走完一輪叫一「輪」。下表是**每一輪開始時** list 的樣子（最後一列是全部結束後）：

<!-- gen: trace(bubble_sort_basic([5, 1, 4, 2, 8]), show=["i", "nums"], lines=["for i in range(n - 1):"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | nums |
|---|---|---|---|---|---|
| 1 | 3 | `for i in range(n - 1):` |  | 0 | [5, 1, 4, 2, 8] |
| 2 | 3 | `for i in range(n - 1):` |  | 1 | [1, 4, 2, 5, 8] |
| 3 | 3 | `for i in range(n - 1):` |  | 2 | [1, 2, 4, 5, 8] |
| 4 | 3 | `for i in range(n - 1):` |  | 3 | [1, 2, 4, 5, 8] |
| 5 | 3 | `for i in range(n - 1):` | 迴圈結束 | 3 | [1, 2, 4, 5, 8] |

<!-- /gen -->

- 第 0 輪（i = 0）：5 一路往後換，換到 8 的前面停下來（5 < 8 不換）。這一輪結束時，**最大的 8 已經在最後**。
- 第 1 輪：4 和 2 交換，之後就已經排好了。
- 第 2、3 輪：其實都沒有交換，白跑了。這就是解法二「提早結束」要省掉的。

每一輪都會把「還沒排好的部分」裡最大的那個推到最後，像泡泡浮上來，所以叫氣泡排序。

### 4. 規律與做法

- 外層 `i` 是第幾輪，**n 個數字最多要 n - 1 輪**（每輪至少固定一個，最後剩一個不用排）。
- 內層 `j` 比較 `nums[j]` 和 `nums[j + 1]`。第 i 輪開始時，最後 i 個已經排好，所以 `j` 只要走到 `n - 2 - i`：`range(n - 1 - i)`。
- 交換用 `nums[j], nums[j + 1] = nums[j + 1], nums[j]`，一行完成。
- 改進：用 `swapped` 記錄這一輪有沒有交換過；一整輪都沒換，代表已經排好，直接 `break`。

### 5. 程式

`sorted(nums)` 是內建的寫法（回傳新的 list），`nums.sort()` 是原地排序；這題考的是不用它們。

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

最後一行：原地修改，回傳的就是原本那個 list（`result is nums` 是 True）。

### 6. 逐行追蹤

`bubble_sort_basic([3, 1, 2])`：

<!-- gen: trace(bubble_sort_basic([3, 1, 2]), show=["i", "j", "nums"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | j | nums |
|---|---|---|---|---|---|---|
| 1 | 2 | `n = len(nums)` |  |  |  | [3, 1, 2] |
| 2 | 3 | `for i in range(n - 1):` |  | 0 |  | [3, 1, 2] |
| 3 | 4 | `for j in range(n - 1 - i):` |  | 0 | 0 | [3, 1, 2] |
| 4 | 5 | `if nums[j] > nums[j + 1]:` | True | 0 | 0 | [3, 1, 2] |
| 5 | 6 | `nums[j], nums[j + 1] = nums[j + 1], nums[j]` |  | 0 | 0 | [1, 3, 2] |
| 6 | 4 | `for j in range(n - 1 - i):` |  | 0 | 1 | [1, 3, 2] |
| 7 | 5 | `if nums[j] > nums[j + 1]:` | True | 0 | 1 | [1, 3, 2] |
| 8 | 6 | `nums[j], nums[j + 1] = nums[j + 1], nums[j]` |  | 0 | 1 | [1, 2, 3] |
| 9 | 4 | `for j in range(n - 1 - i):` | 迴圈結束 | 0 | 1 | [1, 2, 3] |
| 10 | 3 | `for i in range(n - 1):` |  | 1 | 1 | [1, 2, 3] |
| 11 | 4 | `for j in range(n - 1 - i):` |  | 1 | 0 | [1, 2, 3] |
| 12 | 5 | `if nums[j] > nums[j + 1]:` | False | 1 | 0 | [1, 2, 3] |
| 13 | 4 | `for j in range(n - 1 - i):` | 迴圈結束 | 1 | 0 | [1, 2, 3] |
| 14 | 3 | `for i in range(n - 1):` | 迴圈結束 | 1 | 0 | [1, 2, 3] |
| 15 | 7 | `return nums` | [1, 2, 3] | 1 | 0 | [1, 2, 3] |

<!-- /gen -->

已經排好的輸入，解法二只跑一輪就停：`bubble_sort_early_exit([1, 2, 3, 4])`。

<!-- gen: trace(bubble_sort_early_exit([1, 2, 3, 4]), show=["i", "j", "swapped"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | j | swapped |
|---|---|---|---|---|---|---|
| 1 | 2 | `n = len(nums)` |  |  |  |  |
| 2 | 3 | `for i in range(n - 1):` |  | 0 |  |  |
| 3 | 4 | `swapped = False` |  | 0 |  | False |
| 4 | 5 | `for j in range(n - 1 - i):` |  | 0 | 0 | False |
| 5 | 6 | `if nums[j] > nums[j + 1]:` | False | 0 | 0 | False |
| 6 | 5 | `for j in range(n - 1 - i):` |  | 0 | 1 | False |
| 7 | 6 | `if nums[j] > nums[j + 1]:` | False | 0 | 1 | False |
| 8 | 5 | `for j in range(n - 1 - i):` |  | 0 | 2 | False |
| 9 | 6 | `if nums[j] > nums[j + 1]:` | False | 0 | 2 | False |
| 10 | 5 | `for j in range(n - 1 - i):` | 迴圈結束 | 0 | 2 | False |
| 11 | 9 | `if not swapped:` | True | 0 | 2 | False |
| 12 | 10 | `break` |  | 0 | 2 | False |
| 13 | 11 | `return nums` | [1, 2, 3, 4] | 0 | 2 | False |

<!-- /gen -->

第 0 輪比了 3 次都沒交換，`swapped` 還是 False，直接 `break`，不會進第 1 輪。

### 7. 複雜度

| 寫法 | 最壞 / 平均時間 | 最好時間（已排好） | 空間 |
|---|---|---|---|
| 解法一 | O(n²) | O(n²)（照樣跑完每一輪） | O(1) |
| 解法二 | O(n²) | O(n)（一輪就停） | O(1) |

**一句話怎麼講**：「兩層迴圈，比較次數大約是 n 平方除以二，所以是 O(n²)；原地交換，空間 O(1)。加上提早結束的話，已經排好的輸入只要掃一輪，最好情況是 O(n)。」

氣泡排序是**穩定的**：只有左邊「嚴格大於」右邊才交換，相等的兩個不會互換位置。

### 8. 常見錯誤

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

### 9. 追問與變化題

**追問 1：改成由大到小？**

<details>
<summary>答案</summary>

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

</details>

**追問 2：為什麼內層是 `range(n - 1 - i)`，寫 `range(n - 1)` 會錯嗎？**

<details>
<summary>答案</summary>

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

</details>

**追問 3：實務上會用氣泡排序嗎？**

<details>
<summary>答案</summary>

幾乎不會。O(n²) 在資料一多就很慢，Python 內建的 `sorted()` / `list.sort()` 是 Timsort，O(n log n)，而且對「幾乎排好」的資料特別快。面試考氣泡排序是看你能不能把雙層迴圈和交換寫對，見 [7.5](#75-快速排序與合併排序概念加分)。

</details>

### 10. 開場三句

我先確認是原地由小到大排序、不能用 sorted，然後回傳同一個陣列，對嗎？做法是每一輪從頭開始比相鄰的兩個，左邊比較大就交換，這樣一輪下來最大的會被推到最後面，所以 n 個數字最多跑 n 減一輪，而且每一輪可以少比已經排好的尾巴。寫完基本版之後，我會再加一個旗標記錄這一輪有沒有交換，一整輪都沒換就代表已經排好，可以提早結束。

---

## 7.4 選擇排序【常考】

<!-- solution: ch07_04_selection_sort -->

> 練習：[`practice/ch07_04_selection_sort.py`](practice/ch07_04_selection_sort.py) · 自我檢查：`python3 scripts/check.py ch07_04`

### 1. 題目

不用 `sorted()` 和 `list.sort()`，把 `nums` 由小到大排好。

| 輸入 | 輸出 |
|---|---|
| `[64, 25, 12, 22, 11]` | `[11, 12, 22, 25, 64]` |
| `[2, 1, 2]` | `[1, 2, 2]` |
| `[]` | `[]` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以開一個新的 list 嗎？還是要原地排序？ | 決定用哪一種寫法；新 list 版不能改到輸入 | 兩種都寫 |
| 可以用 `min()` 嗎？ | 不行的話要自己用迴圈找最小值 | 不行 |
| 會有重複的數字嗎？ | 重複時要確認不會漏掉或多放 | 會 |

### 3. 小數字手算

`[64, 25, 12, 22, 11]`。規則：每一輪從「還沒排好的部分」找出最小值，和那一段的第一格交換。下表是**每次交換完**的樣子：

<!-- gen: trace(selection_sort_in_place([64, 25, 12, 22, 11]), show=["i", "min_i", "nums"], lines=["nums[i], nums[min_i] = nums[min_i], nums[i]"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | min_i | nums |
|---|---|---|---|---|---|---|
| 1 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 0 | 4 | [11, 25, 12, 22, 64] |
| 2 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 1 | 2 | [11, 12, 25, 22, 64] |
| 3 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 2 | 3 | [11, 12, 22, 25, 64] |
| 4 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 3 | 3 | [11, 12, 22, 25, 64] |

<!-- /gen -->

- 第 0 輪：整個 list 最小的是 index 4 的 11，和 index 0 的 64 交換。
- 第 1 輪：從 index 1 開始找，最小的是 index 2 的 12，和 25 交換。
- 第 3 輪：剩下 25 和 64，最小的 25 已經在 index 3，自己跟自己交換（沒有變化）。
- n 個數字跑 n - 1 輪，最後剩下的那一個一定是最大的。

### 4. 規律與做法

- **直覺版**：複製一份，每次找出最小值，從複製的那份移掉、放進答案。不動到輸入，但每次 `remove` 也要 O(n)。
- **原地版**：外層 `i` 是「這一輪要填的位置」。內層從 `i + 1` 往後找，用 `min_i` 記住**目前最小值的 index**。內層跑完再把 `nums[i]` 和 `nums[min_i]` 交換。
- 記 **index** 而不是記值，因為最後要交換位置，只知道值不知道它在哪裡。

### 5. 程式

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

`rest = nums[:]` 先複製一份，之後 `remove` 才不會改到呼叫者的 list。`remove` 只會移掉**第一個**等於 `smallest` 的值，所以重複的數字一次只移一個，不會漏。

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

第一行：新 list 版不會改到 `nums`。第二行：原地版改掉了 `nums` 本身。

### 6. 逐行追蹤

`selection_sort_in_place([3, 1, 2])`：

<!-- gen: trace(selection_sort_in_place([3, 1, 2]), show=["i", "j", "min_i", "nums"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | j | min_i | nums |
|---|---|---|---|---|---|---|---|
| 1 | 2 | `n = len(nums)` |  |  |  |  | [3, 1, 2] |
| 2 | 3 | `for i in range(n - 1):` |  | 0 |  |  | [3, 1, 2] |
| 3 | 4 | `min_i = i` |  | 0 |  | 0 | [3, 1, 2] |
| 4 | 5 | `for j in range(i + 1, n):` |  | 0 | 1 | 0 | [3, 1, 2] |
| 5 | 6 | `if nums[j] < nums[min_i]:` | True | 0 | 1 | 0 | [3, 1, 2] |
| 6 | 7 | `min_i = j` |  | 0 | 1 | 1 | [3, 1, 2] |
| 7 | 5 | `for j in range(i + 1, n):` |  | 0 | 2 | 1 | [3, 1, 2] |
| 8 | 6 | `if nums[j] < nums[min_i]:` | False | 0 | 2 | 1 | [3, 1, 2] |
| 9 | 5 | `for j in range(i + 1, n):` | 迴圈結束 | 0 | 2 | 1 | [3, 1, 2] |
| 10 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 0 | 2 | 1 | [1, 3, 2] |
| 11 | 3 | `for i in range(n - 1):` |  | 1 | 2 | 1 | [1, 3, 2] |
| 12 | 4 | `min_i = i` |  | 1 | 2 | 1 | [1, 3, 2] |
| 13 | 5 | `for j in range(i + 1, n):` |  | 1 | 2 | 1 | [1, 3, 2] |
| 14 | 6 | `if nums[j] < nums[min_i]:` | True | 1 | 2 | 1 | [1, 3, 2] |
| 15 | 7 | `min_i = j` |  | 1 | 2 | 2 | [1, 3, 2] |
| 16 | 5 | `for j in range(i + 1, n):` | 迴圈結束 | 1 | 2 | 2 | [1, 3, 2] |
| 17 | 8 | `nums[i], nums[min_i] = nums[min_i], nums[i]` |  | 1 | 2 | 2 | [1, 2, 3] |
| 18 | 3 | `for i in range(n - 1):` | 迴圈結束 | 1 | 2 | 2 | [1, 2, 3] |
| 19 | 9 | `return nums` | [1, 2, 3] | 1 | 2 | 2 | [1, 2, 3] |

<!-- /gen -->

### 7. 複雜度

| 寫法 | 時間 | 額外空間 |
|---|---|---|
| 解法一：新 list | O(n²)（每輪找最小值 O(n)、`remove` 也 O(n)） | O(n)（複製一份） |
| 解法二：原地 | O(n²)（就算已經排好也一樣要找） | O(1) |

**一句話怎麼講**：「每一輪都要掃過剩下的部分找最小值，總共大約 n 平方除以二次比較，時間 O(n²)；原地交換的話空間 O(1)。」

和氣泡排序比：比較次數一樣是 O(n²)，但**交換最多只有 n - 1 次**；缺點是已經排好也不會變快，而且**不穩定**（追問 1）。

### 8. 常見錯誤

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

### 9. 追問與變化題

**追問 1：選擇排序穩定嗎？**

<details>
<summary>答案</summary>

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

</details>

**追問 2：氣泡排序和選擇排序差在哪？**

<details>
<summary>答案</summary>

| | 氣泡排序 | 選擇排序 |
|---|---|---|
| 每一輪做什麼 | 相鄰比較、一路交換，把最大的推到最後 | 先找出最小值，最後只交換一次 |
| 交換次數 | 可能很多（O(n²)） | 最多 n - 1 次 |
| 已經排好時 | 加提早結束可以 O(n) | 還是 O(n²) |
| 穩定 | 是 | 否 |

</details>

### 10. 開場三句

我先確認不能用 sorted 和 min，可以原地排序，對嗎？做法是每一輪從還沒排好的部分找出最小值，跟那一段的第一格交換，所以第零輪把最小的放到最前面，第一輪放第二小的，跑 n 減一輪就排好了。要注意我記的是最小值的位置而不是值本身，因為最後要交換，而且內層要跟目前最小的那個比，不是跟第一格比。

---

## 7.5 快速排序與合併排序（概念）【加分】

> 這兩個不會要你在白板上寫，但常被追問「有沒有比 O(n²) 更快的排序？」。講得出下面兩段話和複雜度表就夠了。

### 快速排序（Quick Sort）

**一段話**：挑一個數字當**基準值（pivot）**，把比它小的放左邊、比它大的放右邊，這一步叫「分割」。分割完 pivot 就在它最終的位置上，接著對左右兩邊各自遞迴做同樣的事，直到每一邊只剩 0 或 1 個。平均每一層分割要 O(n)，大約切 log n 層，所以是 O(n log n)；但如果 pivot 每次都挑到最大或最小（例如已排好的陣列又固定挑第一個），每次只切掉一個，會退化成 O(n²)。實務上會隨機挑 pivot 來避免。

### 合併排序（Merge Sort）

**一段話**：把陣列**從中間切成兩半**，各自遞迴排好，再把兩個排好的陣列**合併**成一個（合併的做法就是第 6 章[合併兩個已排序的陣列](06-arrays.md#65-合併兩個已排序的陣列常考)的雙指標）。每一層合併總共要 O(n)，切到只剩一個要 log n 層，所以**不管輸入長怎樣都是 O(n log n)**；缺點是合併時需要 O(n) 的額外空間。它是穩定的。

### 複雜度對照表

| 排序 | 平均時間 | 最壞時間 | 最好時間 | 額外空間 | 穩定 |
|---|---|---|---|---|---|
| 氣泡排序（7.3，含提早結束） | O(n²) | O(n²) | O(n) | O(1) | 是 |
| 選擇排序（7.4） | O(n²) | O(n²) | O(n²) | O(1) | 否 |
| 快速排序 | O(n log n) | O(n²) | O(n log n) | O(log n)（遞迴深度） | 否 |
| 合併排序 | O(n log n) | O(n log n) | O(n log n) | O(n) | 是 |
| Python `sorted()`（Timsort） | O(n log n) | O(n log n) | O(n) | O(n) | 是 |

### 被問到時怎麼講

- **「有沒有更快的排序？」**：「有，快速排序和合併排序都是 O(n log n)。快排是挑基準值分成左右兩邊再遞迴，平均最快但最壞會到 O(n²)；合併排序是切兩半各自排好再合併，一定是 O(n log n)，但要 O(n) 的額外空間。」
- **「Python 的 `sorted()` 用什麼？」**：「Timsort，是合併排序和插入排序的混合，O(n log n)、穩定，對已經部分排好的資料特別快。實務上直接用它，不會自己寫排序。」
- **「什麼是穩定？」**：「相等的元素排完之後，前後順序跟原本一樣。例如先依姓名排、再依分數排，穩定排序能保證同分的人還是照姓名順序。」
