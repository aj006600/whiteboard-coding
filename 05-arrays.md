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
<summary>思路</summary>

- **規律**：拿 `nums[0]` 當起點，從第二個開始走，比目前最大還大就更新最大、比目前最小還小就更新最小，走一次 O(n)。
- **用內建**：`max(nums)`、`min(nums)`，通常會被要求不准用。
- **最常見的錯**：初始值用 0，全是負數時最大值會變成 0；空 list 沒先擋掉，`nums[0]` 會 `IndexError`。變數也別取名 `max`、`min`，會蓋掉內建函式。

</details>

<details>
<summary>解法</summary>

**解法：走一次，同時記住最大和最小**（O(n) 時間、O(1) 空間）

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

print(max_min_loop([3, 7, 1, 9, 4]), max_min_loop([-5]), max_min_loop([]))
```

<!-- output -->
```text
(9, 1) (-5, -5) None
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
<summary>思路</summary>

- **規律**：走一次，記住 `first` 和 `second`。比 `first` 大，舊的 `first` 降成 `second`；不等於 `first` 又比 `second` 大，就更新 `second`。兩個都從 `None` 開始，負數也不會錯。
- **直覺解**：`sorted(set(nums))` 去重複再排序，拿倒數第二個，O(n log n)。
- **先問**：`[5, 5, 3]` 的第二大是 5 還是 3？這題要的是不同的值，所以是 3。
- **最常見的錯**：沒有跳過和最大值一樣的數，`[9, 9, 3]` 的第二大會變成 9。

</details>

<details>
<summary>解法</summary>

**解法一：去重複再排序**（O(n log n) 時間、O(n) 空間）

```python
def second_largest_sort(nums):
    values = sorted(set(nums))
    if len(values) < 2:
        return None
    return values[-2]

print(second_largest_sort([3, 7, 1, 9, 4]), second_largest_sort([5, 5, 3]), second_largest_sort([5, 5]))
```

<!-- output -->
```text
7 3 None
```
<!-- /output -->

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

print(second_largest_one_pass([3, 7, 1, 9, 4]), second_largest_one_pass([5, 5, 3]), second_largest_one_pass([5, 5]))
```

<!-- output -->
```text
7 3 None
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
<summary>思路</summary>

- **規律**：走一次，沒看過才放進結果。用 set 記住看過的值，`x in set` 是 O(1)，整體 O(n)；直接查結果 list 也行，但 `x in list` 要從頭找，整體變 O(n²)。
- **用內建**：`list(dict.fromkeys(nums))`，dict 會保留放進去的順序。
- **最常見的錯**：`list(set(nums))` 不保證順序；邊走訪邊刪元素，後面的往前補，會跳過元素。

</details>

<details>
<summary>解法</summary>

**解法一：查結果 list（O(n²)）**（O(n) 空間）

```python
def dedupe_loop(nums):
    result = []
    for x in nums:
        if x not in result:
            result.append(x)
    return result

print(dedupe_loop([3, 1, 3, 2, 1]), dedupe_loop([]))
```

<!-- output -->
```text
[3, 1, 2] []
```
<!-- /output -->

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

print(dedupe_set([3, 1, 3, 2, 1]), dedupe_set([]))
```

<!-- output -->
```text
[3, 1, 2] []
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
<summary>思路</summary>

- **規律**：走一次，對每個 `x` 算需要的另一半 `need = target - x`。dict 存「看過的數字 → 索引」，`need` 在 dict 裡就找到了；不在，就把自己放進去給後面查。O(n)。
- **先查再放**：先放自己再查，`x` 會跟自己配成一對，`[3, 2, 4]` 找 6 會回傳 `[0, 0]`。
- **已排序的話**：可以不用 dict，左右雙指標往中間夾，和太小就 `left += 1`、太大就 `right -= 1`，O(1) 空間。
- **最常見的錯**：先排序再找，排序後的索引已經不是原本的位置。

</details>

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

print(two_sum_brute([2, 7, 11, 15], 9), two_sum_brute([3, 2, 4], 6), two_sum_brute([1, 2], 7))
```

<!-- output -->
```text
[0, 1] [1, 2] None
```
<!-- /output -->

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

print(two_sum_dict([2, 7, 11, 15], 9), two_sum_dict([3, 2, 4], 6), two_sum_dict([1, 2], 7))
```

<!-- output -->
```text
[0, 1] [1, 2] None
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
<summary>思路</summary>

- **規律**：`i`、`j` 指著 `a`、`b` 還沒拿的第一個，每次拿比較小的放進結果，那一邊往前一格；一邊拿完，另一邊剩下的整段接上。
- **用內建**：`sorted(a + b)`，O((m + n) log(m + n))，沒用到「已經排好」這個條件。
- **最常見的錯**：忘了接剩下的那一段；迴圈條件寫成 `or`，一邊拿完還繼續讀，會 `IndexError`。

</details>

<details>
<summary>解法</summary>

**解法：雙指標**（O(m + n) 時間、O(m + n) 空間）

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

print(merge_two_pointers([1, 3, 5], [2, 4, 6, 8]), merge_two_pointers([], [1, 2]))
```

<!-- output -->
```text
[1, 2, 3, 4, 5, 6, 8] [1, 2]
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
<summary>思路</summary>

- **規律**：1 到 n 的總和是 `n * (n + 1) // 2`，減掉實際的總和就是少掉的數字，不用額外空間。n 是 `len(nums) + 1`，因為少了一個。
- **直覺解**：把 `nums` 放進 set，從 1 數到 n，第一個不在 set 裡的就是答案。
- **最常見的錯**：n 寫成 `len(nums)`，少算了 n 本身；用 `/` 會得到 `4.0` 這種 float。

</details>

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

print(missing_set([3, 1, 5, 2]), missing_set([2, 3]), missing_set([]))
```

<!-- output -->
```text
4 1 1
```
<!-- /output -->

**解法二：總和相減**（O(n) 時間、O(1) 空間）

```python
def missing_sum(nums):
    n = len(nums) + 1
    return n * (n + 1) // 2 - sum(nums)

print(missing_sum([3, 1, 5, 2]), missing_sum([2, 3]), missing_sum([]))
```

<!-- output -->
```text
4 1 1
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
<summary>思路</summary>

- **規律**：`slow` 是下一個非零要放的位置，`fast` 從頭掃到尾，遇到非零就跟 `nums[slow]` 交換，`slow` 往前一格。換到後面的一定是 0，掃完 0 自然都在最後，其他數字的順序不變。
- **直覺解**：建新 list，先放非零的，再補上 0。
- **最常見的錯**：用覆寫代替交換，卻忘了在後面補 0；以為原地修改的函式會回傳結果，它回傳的是 `None`。

</details>

<details>
<summary>解法</summary>

**解法一：建新 list**（O(n) 時間、O(n) 空間）

```python
def move_zeros_new_list(nums):
    result = [x for x in nums if x != 0]
    return result + [0] * (len(nums) - len(result))

print(move_zeros_new_list([0, 1, 0, 3, 12]))
```

<!-- output -->
```text
[1, 3, 12, 0, 0]
```
<!-- /output -->

**解法二：原地修改，雙指標**（O(n) 時間、O(1) 空間）

```python
def move_zeros_in_place(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

nums = [0, 1, 0, 3, 12]
print(move_zeros_in_place(nums), nums)
```

<!-- output -->
```text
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
<summary>思路</summary>

- **規律**：dict 計數走一次，再走一次 dict 找次數最大的。dict 保留放進去的順序，也就是第一次出現的順序。
- **同票**：比較時用 `>` 不用 `>=`，先出現的才不會被後面的蓋掉。
- **用內建**：`Counter(nums).most_common(1)[0][0]`。
- **最常見的錯**：直接 `counts[x] += 1`，第一次看到的 key 會 `KeyError`；`max(counts)` 比的是 key 不是次數，要寫 `max(counts, key=counts.get)`。

</details>

<details>
<summary>解法</summary>

**解法：dict 計數**（O(n) 時間、O(k) 空間，k 是不同元素的個數）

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

print(most_frequent_dict([1, 3, 2, 3, 1, 3]), most_frequent_dict([2, 1, 1, 2]), most_frequent_dict([]))
```

<!-- output -->
```text
3 2 None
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
<summary>思路</summary>

- **規律**：如果今天賣，最好的買點一定是今天以前最便宜的那天。走一次，記住目前看過的最低價 `lowest`，今天賣的利潤是 `p - lowest`，再跟目前最好的比。
- **直覺解**：每一天買、之後的每一天賣，全部試過，O(n²)。
- **最常見的錯**：用最高價減最低價，但最高價可能在最低價前面（`[7, 1, 5, 3, 6, 4]` 會算出 6，正確是 5）；`lowest` 從 0 開始，算出來的會是最高價。

</details>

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

print(max_profit_brute([7, 1, 5, 3, 6, 4]), max_profit_brute([7, 6, 4, 3, 1]))
```

<!-- output -->
```text
5 0
```
<!-- /output -->

**解法：走一次，記住到今天為止的最低價**（面試的主解；O(n) 時間、O(1) 空間）

```python
def max_profit(prices):
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best

print(max_profit([7, 1, 5, 3, 6, 4]), max_profit([7, 6, 4, 3, 1]), max_profit([]))
```

<!-- output -->
```text
5 0 0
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
<summary>思路</summary>

- **規律**：Kadane。`current` 是「以目前這一格結尾」的最大和：接在前面那段後面（`current + x`），或從自己重新開始（`x`），取比較大的，也就是前面累積的和是負的就丟掉。`best` 記住看過最大的 `current`。
- **直覺解**：每個起點往右一路加，記住最大的和，O(n²)。
- **最常見的錯**：`best` 從 0 開始，全是負數時會回傳 0，但題目要至少選一個，`[-3, -1, -2]` 應該是 -1。

</details>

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

print(max_subarray_brute([-2, 1, -3, 4, -1, 2, 1, -5, 4]), max_subarray_brute([-3, -1, -2]))
```

<!-- output -->
```text
6 -1
```
<!-- /output -->

**解法二：Kadane**（O(n) 時間、O(1) 空間）

```python
def max_subarray_kadane(nums):
    best = nums[0]
    current = 0
    for x in nums:
        current = max(x, current + x)
        best = max(best, current)
    return best

print(max_subarray_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]), max_subarray_kadane([-3, -1, -2]))
```

<!-- output -->
```text
6 -1
```
<!-- /output -->

</details>
