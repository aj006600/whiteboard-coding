# 第 5 章 陣列題【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 5.1 | [找最大值和最小值](#51-找最大值和最小值常考) | 【常考】 |
| 5.2 | [找第二大的數](#52-找第二大的數常考) | 【常考】 |
| 5.3 | [去除重複但保留順序](#53-去除重複但保留順序常考) | 【常考】 |
| 5.4 | [兩數之和](#54-兩數之和常考) | 【常考】 |
| 5.5 | [合併兩個已排序的陣列](#55-合併兩個已排序的陣列常考) | 【常考】 |
| 5.6 | [找出缺少的數字](#56-找出缺少的數字常考) | 【常考】 |
| 5.7 | [把零移到最後](#57-把零移到最後常考) | 【常考】 |
| 5.8 | [找出現最多次的元素](#58-找出現最多次的元素常考) | 【常考】 |
| 5.9 | [買賣股票的最佳時機](#59-買賣股票的最佳時機常考) | 【常考】 |
| 5.10 | [最大連續子陣列和](#510-最大連續子陣列和加分) | 【加分】 |
| 5.11 | [三數之和](#511-三數之和加分) | 【加分】 |

---

## 5.1 找最大值和最小值【常考】

<!-- solution: ch05_01_max_min -->

> 練習：[`practice/ch05_01_max_min.py`](practice/ch05_01_max_min.py) · 自我檢查：`python3 scripts/check.py ch05_01`

### 題目

回傳 list 裡的最大值和最小值 `(最大, 最小)`；空 list 回傳 `None`。通常會要求**不能用 `max`、`min`**。

| 輸入 | 輸出 |
|---|---|
| `[3, 7, 1, 9, 4]` | `(9, 1)` |
| `[-5]` | `(-5, -5)` |
| `[]` | `None` |

<details>
<summary>解法</summary>

**用內建**（O(n) 時間、O(1) 空間）

```python
def max_min_builtin(nums):
    if not nums:
        return None
    return max(nums), min(nums)
```

**不用內建：走一次同時記住最大和最小**（O(n) 時間、O(1) 空間）

```python
def max_min_loop(nums):
    if not nums:
        return None
    biggest = nums[0]
    smallest = nums[0]
    for x in nums[1:]:
        if x > biggest:
            biggest = x
        if x < smallest:
            smallest = x
    return biggest, smallest
```

```python
for nums in ([3, 7, 1, 9, 4], [-5], [-3, -8, -1], []):
    print(nums, max_min_builtin(nums), max_min_loop(nums))
```

<!-- output -->
```text
[3, 7, 1, 9, 4] (9, 1) (9, 1)
[-5] (-5, -5) (-5, -5)
[-3, -8, -1] (-1, -8) (-1, -8)
[] None None
```
<!-- /output -->

</details>

---

## 5.2 找第二大的數【常考】

<!-- solution: ch05_02_second_largest -->

> 練習：[`practice/ch05_02_second_largest.py`](practice/ch05_02_second_largest.py) · 自我檢查：`python3 scripts/check.py ch05_02`

### 題目

回傳 list 裡第二大的**不同的值**；不存在（空 list、只有一種值）回傳 `None`。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[3, 7, 1, 9, 4]` | `7` | |
| `[5, 5, 3]` | `3` | 5 是最大，第二大的「不同的值」是 3 |
| `[5, 5]` | `None` | 只有一種值 |

<details>
<summary>解法</summary>

**解法一：去重複再排序**（O(n log n) 時間、O(n) 空間）

```python
def second_largest_sort(nums):
    values = sorted(set(nums))
    if len(values) < 2:
        return None
    return values[-2]
```

**解法二：走一次，記住最大和第二大**（O(n) 時間、O(1) 空間）

```python
def second_largest_one_pass(nums):
    first = None
    second = None
    for x in nums:
        if first is None or x > first:
            second = first
            first = x
        elif x != first and (second is None or x > second):
            second = x
    return second
```

```python
for nums in ([3, 7, 1, 9, 4], [5, 5, 3], [5, 9, 9, 7], [-3, -8, -1], [5, 5], []):
    print(nums, second_largest_sort(nums), second_largest_one_pass(nums))
```

<!-- output -->
```text
[3, 7, 1, 9, 4] 7 7
[5, 5, 3] 3 3
[5, 9, 9, 7] 7 7
[-3, -8, -1] -3 -3
[5, 5] None None
[] None None
```
<!-- /output -->

</details>

---

## 5.3 去除重複但保留順序【常考】

<!-- solution: ch05_03_remove_duplicates -->

> 練習：[`practice/ch05_03_remove_duplicates.py`](practice/ch05_03_remove_duplicates.py) · 自我檢查：`python3 scripts/check.py ch05_03`

### 題目

回傳一個新 list：每個值只留**第一次出現**的那個，順序和原本一樣。

| 輸入 | 輸出 |
|---|---|
| `[3, 1, 3, 2, 1]` | `[3, 1, 2]` |
| `[2, 2, 2]` | `[2]` |
| `[]` | `[]` |

<details>
<summary>解法</summary>

**用內建**（O(n) 時間、O(n) 空間）

```python
def dedupe_builtin(nums):
    return list(dict.fromkeys(nums))
```

**解法一：查結果 list（O(n²)）**（O(n) 空間）

```python
def dedupe_loop(nums):
    result = []
    for x in nums:
        if x not in result:
            result.append(x)
    return result
```

**解法二：用 set 記住看過的（O(n)）**（O(n) 空間）

```python
def dedupe_set(nums):
    seen = set()
    result = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result
```

```python
for nums in ([3, 1, 3, 2, 1], ["b", "a", "b", "c"], [2, 2, 2], []):
    print(nums, dedupe_builtin(nums), dedupe_loop(nums), dedupe_set(nums))
```

<!-- output -->
```text
[3, 1, 3, 2, 1] [3, 1, 2] [3, 1, 2] [3, 1, 2]
['b', 'a', 'b', 'c'] ['b', 'a', 'c'] ['b', 'a', 'c'] ['b', 'a', 'c']
[2, 2, 2] [2] [2] [2]
[] [] [] []
```
<!-- /output -->

</details>

---

## 5.4 兩數之和【常考】

<!-- solution: ch05_04_two_sum -->

> 練習：[`practice/ch05_04_two_sum.py`](practice/ch05_04_two_sum.py) · 自我檢查：`python3 scripts/check.py ch05_04`

### 題目

找出 list 裡兩個**不同位置**的數字，加起來等於 `target`，回傳它們的索引 `[i, j]`（`i < j`）。找不到回傳 `None`。（LeetCode 1）

| 輸入 | 輸出 |
|---|---|
| `nums = [2, 7, 11, 15], target = 9` | `[0, 1]` |
| `nums = [3, 2, 4], target = 6` | `[1, 2]` |
| `nums = [3, 3], target = 6` | `[0, 1]` |
| `nums = [1, 2], target = 7` | `None` |

<details>
<summary>解法</summary>

**解法一：暴力，每一對都試**（O(n²) 時間、O(1) 空間）

```python
def two_sum_brute(nums, target):
    for j in range(len(nums)):
        for i in range(j):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None
```

**解法二：dict 記住「看過的數字 → 索引」**（O(n) 時間、O(n) 空間）

```python
def two_sum_dict(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], j]
        seen[x] = j
    return None
```

```python
cases = [([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6), ([1, 2], 7)]
for nums, target in cases:
    print(nums, target, two_sum_brute(nums, target), two_sum_dict(nums, target))
```

<!-- output -->
```text
[2, 7, 11, 15] 9 [0, 1] [0, 1]
[3, 2, 4] 6 [1, 2] [1, 2]
[3, 3] 6 [0, 1] [0, 1]
[1, 2] 7 None None
```
<!-- /output -->

</details>

---

## 5.5 合併兩個已排序的陣列【常考】

<!-- solution: ch05_05_merge_sorted -->

> 練習：[`practice/ch05_05_merge_sorted.py`](practice/ch05_05_merge_sorted.py) · 自我檢查：`python3 scripts/check.py ch05_05`

### 題目

`a` 和 `b` 都已經由小到大排好，回傳合併後、一樣由小到大排好的**新 list**。

| 輸入 | 輸出 |
|---|---|
| `a = [1, 3, 5], b = [2, 4, 6, 8]` | `[1, 2, 3, 4, 5, 6, 8]` |
| `a = [], b = [1, 2]` | `[1, 2]` |

<details>
<summary>解法</summary>

**用內建**（O((m + n) log(m + n)) 時間、O(m + n) 空間）

```python
def merge_builtin(a, b):
    return sorted(a + b)
```

**解法一：雙指標**（O(m + n) 時間、O(m + n) 空間）

```python
def merge_two_pointers(a, b):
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

```python
for a, b in (([1, 3, 5], [2, 4, 6, 8]), ([1, 2, 2], [2, 3]), ([], [1, 2]), ([], [])):
    print(a, b, merge_builtin(a, b), merge_two_pointers(a, b))
```

<!-- output -->
```text
[1, 3, 5] [2, 4, 6, 8] [1, 2, 3, 4, 5, 6, 8] [1, 2, 3, 4, 5, 6, 8]
[1, 2, 2] [2, 3] [1, 2, 2, 2, 3] [1, 2, 2, 2, 3]
[] [1, 2] [1, 2] [1, 2]
[] [] [] []
```
<!-- /output -->

</details>

---

## 5.6 找出缺少的數字【常考】

<!-- solution: ch05_06_missing_number -->

> 練習：[`practice/ch05_06_missing_number.py`](practice/ch05_06_missing_number.py) · 自我檢查：`python3 scripts/check.py ch05_06`

### 題目

`nums` 裡有 1 到 n 中的 n - 1 個數字，每個最多一次、順序不定，**剛好少了一個**。回傳少掉的那個。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[3, 1, 5, 2]` | `4` | n = 5 |
| `[2, 3]` | `1` | n = 3 |
| `[]` | `1` | n = 1 |

<details>
<summary>解法</summary>

**解法一：set**（O(n) 時間、O(n) 空間）

```python
def missing_set(nums):
    n = len(nums) + 1
    seen = set(nums)
    for x in range(1, n + 1):
        if x not in seen:
            return x
```

**解法二：總和相減**（O(n) 時間、O(1) 空間）

```python
def missing_sum(nums):
    n = len(nums) + 1
    return n * (n + 1) // 2 - sum(nums)
```

```python
for nums in ([3, 1, 5, 2], [2, 3], [1, 2], []):
    print(nums, missing_set(nums), missing_sum(nums))
```

<!-- output -->
```text
[3, 1, 5, 2] 4 4
[2, 3] 1 1
[1, 2] 3 3
[] 1 1
```
<!-- /output -->

</details>

---

## 5.7 把零移到最後【常考】

<!-- solution: ch05_07_move_zeros -->

> 練習：[`practice/ch05_07_move_zeros.py`](practice/ch05_07_move_zeros.py) · 自我檢查：`python3 scripts/check.py ch05_07`

### 題目

把 list 裡的 0 都移到最後，**其他數字保持原本的先後順序**。（LeetCode 283 要求原地修改）

| 輸入 | 輸出 |
|---|---|
| `[0, 1, 0, 3, 12]` | `[1, 3, 12, 0, 0]` |
| `[0, 0, 1]` | `[1, 0, 0]` |
| `[1, 2]` | `[1, 2]` |

<details>
<summary>解法</summary>

**解法一：建新 list**（O(n) 時間、O(n) 空間）

```python
def move_zeros_new_list(nums):
    result = [x for x in nums if x != 0]
    return result + [0] * (len(nums) - len(result))
```

**解法二：原地修改，雙指標**（O(n) 時間、O(1) 空間）

```python
def move_zeros_in_place(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
```

```python
nums = [0, 1, 0, 3, 12]
print(move_zeros_new_list(nums), nums)
print(move_zeros_in_place(nums), nums)
```

<!-- output -->
```text
[1, 3, 12, 0, 0] [0, 1, 0, 3, 12]
None [1, 3, 12, 0, 0]
```
<!-- /output -->

</details>

---

## 5.8 找出現最多次的元素【常考】

<!-- solution: ch05_08_most_frequent -->

> 練習：[`practice/ch05_08_most_frequent.py`](practice/ch05_08_most_frequent.py) · 自我檢查：`python3 scripts/check.py ch05_08`

### 題目

回傳 list 裡出現最多次的元素；同樣多次時回傳**最先出現**的那個；空 list 回傳 `None`。

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[1, 3, 2, 3, 1, 3]` | `3` | 3 出現 3 次 |
| `[2, 1, 1, 2]` | `2` | 1 和 2 都出現 2 次，2 先出現 |
| `[]` | `None` | |

<details>
<summary>解法</summary>

**用內建：`Counter`**（O(n) 時間、O(k) 空間，k 是不同元素的個數）

```python
from collections import Counter

def most_frequent_builtin(nums):
    if not nums:
        return None
    return Counter(nums).most_common(1)[0][0]
```

**解法一：暴力**（O(n²) 時間、O(1) 空間）

```python
def most_frequent_brute(nums):
    best = None
    best_count = 0
    for x in nums:
        c = nums.count(x)
        if c > best_count:
            best = x
            best_count = c
    return best
```

**解法二：dict 計數**（O(n) 時間、O(k) 空間）

```python
def most_frequent_dict(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    best = None
    best_count = 0
    for x, c in counts.items():
        if c > best_count:
            best = x
            best_count = c
    return best
```

```python
for nums in ([1, 3, 2, 3, 1, 3], [2, 1, 1, 2], ["a", "b", "b"], []):
    print(nums, most_frequent_builtin(nums), most_frequent_brute(nums), most_frequent_dict(nums))
```

<!-- output -->
```text
[1, 3, 2, 3, 1, 3] 3 3 3
[2, 1, 1, 2] 2 2 2
['a', 'b', 'b'] b b b
[] None None None
```
<!-- /output -->

</details>

---

## 5.9 買賣股票的最佳時機【常考】

<!-- solution: ch05_09_best_time_to_buy_sell_stock -->

> 練習：[`practice/ch05_09_best_time_to_buy_sell_stock.py`](practice/ch05_09_best_time_to_buy_sell_stock.py) · 自我檢查：`python3 scripts/check.py ch05_09`

### 題目

`prices[i]` 是第 i 天的股價。只能買一次、賣一次，而且要先買才能賣。回傳最多能賺多少；怎麼買賣都賺不到錢就回傳 0。（LeetCode 121）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[7, 1, 5, 3, 6, 4]` | `5` | 用 1 買、用 6 賣 |
| `[7, 6, 4, 3, 1]` | `0` | 一路跌，不買 |
| `[]` | `0` | |

<details>
<summary>解法</summary>

**最直覺：每一天買、之後的每一天賣，全部試過**（O(n²) 時間、O(1) 空間）

```python
def max_profit_brute(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best
```

**解法：走一次，記住到今天為止的最低價**（面試的主解；O(n) 時間、O(1) 空間）

```python
def max_profit(prices):
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best
```

```python
for prices in ([7, 1, 5, 3, 6, 4], [7, 6, 4, 3, 1], [], [5]):
    print(prices, max_profit_brute(prices), max_profit(prices))
```

<!-- output -->
```text
[7, 1, 5, 3, 6, 4] 5 5
[7, 6, 4, 3, 1] 0 0
[] 0 0
[5] 0 0
```
<!-- /output -->

</details>

---

## 5.10 最大連續子陣列和【加分】

<!-- solution: ch05_10_max_subarray -->

> 練習：[`practice/ch05_10_max_subarray.py`](practice/ch05_10_max_subarray.py) · 自我檢查：`python3 scripts/check.py ch05_10`

### 題目

找出**連續的一段**（至少一個元素），讓這段的總和最大，回傳這個總和。（LeetCode 53）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` | `6` | `[4, -1, 2, 1]` |
| `[5, 4, -1, 7, 8]` | `23` | 整段 |
| `[-3, -1, -2]` | `-1` | 全負數時取最大的一個 |

<details>
<summary>解法</summary>

**解法一：暴力**（O(n²) 時間、O(1) 空間）

```python
def max_subarray_brute(nums):
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best
```

**解法二：Kadane**（O(n) 時間、O(1) 空間）

```python
def max_subarray_kadane(nums):
    best = nums[0]
    current = 0
    for x in nums:
        current = max(x, current + x)
        best = max(best, current)
    return best
```

```python
for nums in ([-2, 1, -3, 4, -1, 2, 1, -5, 4], [5, 4, -1, 7, 8], [-3, -1, -2]):
    print(nums, max_subarray_brute(nums), max_subarray_kadane(nums))
```

<!-- output -->
```text
[-2, 1, -3, 4, -1, 2, 1, -5, 4] 6 6
[5, 4, -1, 7, 8] 23 23
[-3, -1, -2] -1 -1
```
<!-- /output -->

</details>

---

## 5.11 三數之和【加分】

<!-- solution: ch05_11_three_sum -->

> 練習：[`practice/ch05_11_three_sum.py`](practice/ch05_11_three_sum.py) · 自我檢查：`python3 scripts/check.py ch05_11`

### 題目

找出 `nums` 裡所有「三個數加起來是 0」的組合。每個組合由小到大排好，組合之間不能重複，整個答案也由小到大排好。（LeetCode 15）

| 輸入 | 輸出 |
|---|---|
| `[-1, 0, 1, 2, -1, -4]` | `[[-1, -1, 2], [-1, 0, 1]]` |
| `[0, 1, 1]` | `[]` |
| `[0, 0, 0, 0]` | `[[0, 0, 0]]` |

<details>
<summary>解法</summary>

**最直覺：三層迴圈，用 set 去掉重複**（O(n³) 時間、O(答案的組數) 空間）

```python
def three_sum_brute(nums):
    found = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return sorted(list(t) for t in found)
```

**解法：排序後固定一個，另外兩個用左右雙指標**（面試的主解；O(n²) 時間、O(n) 空間）

```python
def three_sum(nums):
    nums = sorted(nums)
    result = []
    n = len(nums)
    for i in range(n - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return result
```

```python
for nums in ([-1, 0, 1, 2, -1, -4], [0, 1, 1], [0, 0, 0, 0], [-2, 0, 0, 2, 2]):
    print(nums, three_sum_brute(nums), three_sum(nums))
```

<!-- output -->
```text
[-1, 0, 1, 2, -1, -4] [[-1, -1, 2], [-1, 0, 1]] [[-1, -1, 2], [-1, 0, 1]]
[0, 1, 1] [] []
[0, 0, 0, 0] [[0, 0, 0]] [[0, 0, 0]]
[-2, 0, 0, 2, 2] [[-2, 0, 2]] [[-2, 0, 2]]
```
<!-- /output -->

</details>
