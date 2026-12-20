# 第 5 章 陣列題【常考】

> **一句話重點**：陣列題幾乎都是「走一次，邊走邊記住某個東西」：目前最大的值、看過的數字（set）、數字對應的索引（dict），或第二個指標的位置。先寫最直覺的雙層迴圈 O(n²)，再問自己「能不能只走一次」，答案通常是多一個 set、dict 或指標。開口先問：能不能用內建、空 list 回傳什麼、原地改還是回傳新的、有沒有負數和重複值。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 5.1 | [找最大值和最小值](#51-找最大值和最小值常考) | 【常考】 | 拿第一個當起點，走一次同時更新最大和最小；初始值不能用 0 |
| 5.2 | [找第二大的數](#52-找第二大的數常考) | 【常考】 | 記住 `first`、`second`：比 `first` 大就讓位，介於中間就更新 `second`；重複值要跳過 |
| 5.3 | [去除重複但保留順序](#53-去除重複但保留順序常考) | 【常考】 | 用 set 記住看過的，沒看過才放進結果；`list(set(...))` 會打亂順序 |
| 5.4 | [兩數之和](#54-兩數之和常考) | 【常考】 | dict 存「看過的數字 → 索引」，先查 `target - x` 再把自己放進去 |
| 5.5 | [合併兩個已排序的陣列](#55-合併兩個已排序的陣列常考) | 【常考】 | 雙指標每次拿比較小的；一邊拿完，另一邊剩下的整段接上 |
| 5.6 | [找出缺少的數字](#56-找出缺少的數字常考) | 【常考】 | 1 到 n 的總和減掉實際總和；n 是 `len(nums) + 1` |
| 5.7 | [把零移到最後](#57-把零移到最後常考) | 【常考】 | `slow` 指向下一個非零要放的位置，`fast` 遇到非零就交換過去 |
| 5.8 | [找出現最多次的元素](#58-找出現最多次的元素常考) | 【常考】 | dict 計數走一次，再找次數最多的；同票用 `>` 才會留下先出現的 |
| 5.9 | [反轉陣列](#59-反轉陣列常考) | 【常考】 | 左右兩端交換往中間走，`left < right` 就停 |
| 5.10 | [最大連續子陣列和](#510-最大連續子陣列和加分) | 【加分】 | Kadane：前面累積的和如果是負的，就從自己重新開始 |
| 5.11 | [買賣股票的最佳時機](#511-買賣股票的最佳時機常考) | 【常考】 | 走一次，記住到今天為止的最低價，今天賣的利潤 = 今天價格 - 最低價；初始值用無限大不用 0 |
| 5.12 | [三數之和](#512-三數之和加分) | 【加分】 | 排序後固定一個數，另外兩個用左右雙指標；一樣的數字跳過才不會重複 |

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

### 解法

**用內建**

```python
def max_min_builtin(nums):
    if not nums:
        return None
    return max(nums), min(nums)
```

**不用內建：走一次同時記住最大和最小**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `max`、`min` 嗎？ | 可以的話一行就好，通常是不行 | 兩版都寫 |
| 空 list 要回傳什麼？ | `max([])` 會報錯，`nums[0]` 也會 | 回傳 `None` |
| 會有負數嗎？ | 初始值如果設成 0，全負數就錯了 | 會 |

</details>

<details>
<summary>規律與做法</summary>

- 拿 `nums[0]` 當起點，**不要用 0**：全部是負數時，0 會被當成最大值。
- 從第二個開始走，比目前最大還大就更新最大，比目前最小還小就更新最小。
- 空 list 一開始就擋掉，不然 `nums[0]` 會 `IndexError`。

**不用內建：走一次同時記住最大和最小**

變數不要取名叫 `max`、`min`，會蓋掉內建函式，後面想用就壞了。

</details>

<details>
<summary>複雜度</summary>

兩種都是時間 O(n)、空間 O(1)。內建版其實走了兩次（`max` 一次、`min` 一次），還是 O(n)。

**一句話怎麼講**：「每個數字只看一次、只用兩個變數，時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：初始值用 0**

```python
def max_min_zero_wrong(nums):
    biggest = 0
    smallest = 0
    for x in nums:
        if x > biggest:
            biggest = x
        if x < smallest:
            smallest = x
    return biggest, smallest

print(max_min_zero_wrong([-3, -8, -1]), max_min_loop([-3, -8, -1]))
print(max_min_zero_wrong([5, 2, 8]), max_min_loop([5, 2, 8]))
```

<!-- output -->
```text
(0, -8) (-1, -8)
(8, 0) (8, 2)
```
<!-- /output -->

全負數時最大值變成 0，全正數時最小值變成 0，兩個都是 list 裡根本沒有的數字。

**錯誤 2：沒擋空 list**

<!-- verify: error IndexError -->

```python
def max_min_no_check(nums):
    biggest = nums[0]
    smallest = nums[0]
    for x in nums[1:]:
        if x > biggest:
            biggest = x
        if x < smallest:
            smallest = x
    return biggest, smallest

print(max_min_no_check([]))
```

<!-- output -->
```text
IndexError: list index out of range
```
<!-- /output -->

內建的也一樣會報錯，只是錯誤類型不同：

<!-- verify: error ValueError -->

```python
print(max([]))
```

<!-- output -->
```text
ValueError: max() iterable argument is empty
```
<!-- /output -->

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：要回傳最大值的位置（索引）？**

記住索引而不是值，比較時用 `nums[i]`：

```python
def index_of_max(nums):
    if not nums:
        return None
    best = 0
    for i in range(1, len(nums)):
        if nums[i] > nums[best]:
            best = i
    return best

print(index_of_max([3, 7, 1, 9, 4]), index_of_max([9, 2, 9]))
```

<!-- output -->
```text
3 0
```
<!-- /output -->

有兩個一樣大時，用 `>` 會留下第一個出現的。

**追問 2：初始值可以用 `float("-inf")` 和 `float("inf")` 嗎？**

可以，這樣迴圈可以從第一個開始走，不用切 `nums[1:]`。但空 list 時不會報錯，而是回傳兩個無限大，所以一樣要先擋：

```python
def max_min_inf(nums):
    biggest = float("-inf")
    smallest = float("inf")
    for x in nums:
        if x > biggest:
            biggest = x
        if x < smallest:
            smallest = x
    return biggest, smallest

print(max_min_inf([3, 7, 1]), max_min_inf([]))
```

<!-- output -->
```text
(7, 1) (-inf, inf)
```
<!-- /output -->

**追問 3：`nums[1:]` 有什麼代價？**

切片會複製出一個新的 list，多用 O(n) 空間。在意的話改成 `for i in range(1, len(nums))`，用 `nums[i]` 取值，空間就是 O(1)。面試時先寫好讀的版本，被問到再改。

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

### 解法

**解法一：去重複再排序**

```python
def second_largest_sort(nums):
    values = sorted(set(nums))
    if len(values) < 2:
        return None
    return values[-2]
```

**解法二：走一次，記住最大和第二大**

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

<details>
<summary>容易看錯的地方</summary>

- `[5, 5, 3]` 的第二大是 5 還是 3？兩種解讀都有人出，**一定要問**。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 重複的值算不算？ | 決定 `[5, 5, 3]` 回傳 5 還是 3 | 以不同的值算，回傳 3 |
| 不存在時回傳什麼？ | 空 list、`[4]`、`[5, 5]` 都沒有第二大 | `None` |
| 可以排序嗎？ | 排序最簡單，但是 O(n log n) | 兩版都寫 |

</details>

<details>
<summary>規律與做法</summary>

- **排序版**：`sorted(set(nums))` 去重複再排序，拿 `[-2]`。
- **走一次版**：記住 `first`（最大）和 `second`（第二大），每看到一個 `x`：
  - `x` 比 `first` 大：舊的 `first` 降級成 `second`，`x` 變成新的 `first`。
  - `x` 不等於 `first`，而且比 `second` 大：`x` 變成新的 `second`。
  - 其他（包括 `x == first`）：不用動。
- 兩個都從 `None` 開始，代表「還沒有」，這樣負數也不會出錯。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 去重複再排序 | O(n log n) | O(n)（set 和排序後的 list） |
| 走一次 | O(n) | O(1) |

**一句話怎麼講**：「排序版是 O(n log n)；只走一次、記住最大和第二大兩個變數，時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：沒有跳過和最大值一樣的數**

```python
def second_largest_dup_wrong(nums):
    first = None
    second = None
    for x in nums:
        if first is None or x > first:
            second = first
            first = x
        elif second is None or x > second:
            second = x
    return second

print(second_largest_dup_wrong([5, 9, 9, 7]), second_largest_one_pass([5, 9, 9, 7]))
```

<!-- output -->
```text
9 7
```
<!-- /output -->

第二個 9 跑進了 `elif`，把 `second` 也設成 9。

**錯誤 2：排序但沒去重複**

```python
def second_largest_no_set(nums):
    return sorted(nums)[-2]

print(second_largest_no_set([5, 5, 3]), second_largest_sort([5, 5, 3]))
```

<!-- output -->
```text
5 3
```
<!-- /output -->

如果面試官要的是「不同的值」，這就錯了；而且只有一個元素時會 `IndexError`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：找第 k 大的不同值？**

排序版直接推廣：

```python
def kth_largest(nums, k):
    values = sorted(set(nums))
    if len(values) < k:
        return None
    return values[-k]

print(kth_largest([3, 7, 1, 9, 4], 1), kth_largest([3, 7, 1, 9, 4], 3), kth_largest([5, 5], 2))
```

<!-- output -->
```text
9 4 None
```
<!-- /output -->

k 很小、n 很大時，可以提 `heapq.nlargest`，只維護 k 個元素，時間 O(n log k)。

**追問 2：如果重複的值也算（`[5, 5, 3]` 要回傳 5）？**

不用去重複，直接排序拿倒數第二個，記得擋長度：

```python
def second_largest_with_dup(nums):
    if len(nums) < 2:
        return None
    return sorted(nums)[-2]

print(second_largest_with_dup([5, 5, 3]), second_largest_with_dup([4]))
```

<!-- output -->
```text
5 None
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

### 解法

**用內建**

```python
def dedupe_builtin(nums):
    return list(dict.fromkeys(nums))
```

**解法一：查結果 list（O(n²)）**

```python
def dedupe_loop(nums):
    result = []
    for x in nums:
        if x not in result:
            result.append(x)
    return result
```

**解法二：用 set 記住看過的（O(n)）**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 順序要保留嗎？ | 不用的話 `list(set(nums))` 就好 | 要保留 |
| 留第一次還是最後一次出現的？ | 兩種結果順序不同 | 第一次 |
| 回傳新的，還是原地修改？ | 原地刪除比較難寫，也容易寫錯 | 回傳新的 |
| 元素是數字、字串，還是 list？ | list 不能放進 set（unhashable） | 數字或字串 |

</details>

<details>
<summary>規律與做法</summary>

- 走一次，沒看過才放進結果。
- 「看過嗎」直接查結果 list 也可以，但 `x in list` 要從頭找，是 O(n)，整體變 O(n²)。
- 另外放一個 set 記住看過的值，`x in set` 是 O(1)，整體 O(n)。
- Python 3.7 之後 dict 會保留放進去的順序，所以 `dict.fromkeys(nums)` 的 key 就是去重複、保留順序的結果。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 查結果 list | O(n²)（每次 `in` 都是 O(n)） | O(n) |
| set | O(n) | O(n) |
| `dict.fromkeys` | O(n) | O(n) |

**一句話怎麼講**：「用 set 記住看過的值，查詢是 O(1)，所以整體 O(n)，代價是多用 O(n) 的空間。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：`list(set(nums))` 不保證順序**

```python
print(list(set([3, 1, 3, 2, 1])), dedupe_set([3, 1, 3, 2, 1]))
```

<!-- output -->
```text
[1, 2, 3] [3, 1, 2]
```
<!-- /output -->

set 沒有順序，轉回 list 的順序跟原本無關。這裡看起來剛好排好了，換成字串時每次執行的順序甚至可能不同。

**錯誤 2：一邊走一邊刪**

```python
def dedupe_remove_wrong(nums):
    for x in nums:
        if nums.count(x) > 1:
            nums.remove(x)
    return nums

print(dedupe_remove_wrong([2, 2, 2, 2]))
```

<!-- output -->
```text
[2, 2]
```
<!-- /output -->

刪掉一個元素，後面的元素會往前補，迴圈的位置卻繼續往後走，所以會跳過元素。**不要在 `for` 走訪 list 的時候刪它的元素**；而且這還會改到呼叫者的 list。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：如果已經排序，要原地去重複，回傳剩幾個？**（LeetCode 26）

排好序的話，重複的一定相鄰。雙指標：`slow` 是下一個不重複的值要放的位置，`fast` 往前掃，遇到跟前一個不一樣的就放到 `slow`：

```python
def dedupe_sorted_in_place(nums):
    if not nums:
        return 0
    slow = 1
    for fast in range(1, len(nums)):
        if nums[fast] != nums[fast - 1]:
            nums[slow] = nums[fast]
            slow += 1
    return slow

nums = [1, 1, 2, 3, 3, 3, 4]
k = dedupe_sorted_in_place(nums)
print(k, nums[:k])
```

<!-- output -->
```text
4 [1, 2, 3, 4]
```
<!-- /output -->

時間 O(n)、空間 O(1)。`nums[k:]` 後面的值不重要。

**追問 2：元素是 list 呢？**

list 是可變的，不能放進 set：

<!-- verify: error TypeError -->

```python
print(dedupe_set([[1, 2], [1, 2], [3]]))
```

<!-- output -->
```text
TypeError: unhashable type: 'list'
```
<!-- /output -->

轉成 tuple 再放進 set（tuple 不可變，可以 hash），或是退回 `in list` 的 O(n²) 版本。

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

### 解法

**解法一：暴力，每一對都試**

```python
def two_sum_brute(nums, target):
    for j in range(len(nums)):
        for i in range(j):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None
```

**解法二：dict 記住「看過的數字 → 索引」**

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

<details>
<summary>容易看錯的地方</summary>

- `[3, 2, 4]`、`target = 6`，不能回傳 `[0, 0]`（3 + 3），同一個位置不能用兩次。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 回傳索引還是數值？ | 索引的話就不能先排序（排序會打亂位置） | 索引 |
| 一定有答案嗎？有多組怎麼辦？ | 決定找不到時回傳什麼 | 找不到回傳 `None`，多組回傳任一組 |
| list 有排序嗎？ | 有排序可以用雙指標，空間 O(1) | 沒有 |

</details>

<details>
<summary>規律與做法</summary>

- **暴力**：兩層迴圈試每一對，O(n²)。
- **dict**：走一次，對每個 `x` 算出需要的另一半 `need = target - x`：
  - `need` 在 dict 裡：找到了，回傳 `[seen[need], j]`。
  - 不在：把 `x → j` 放進 dict，給後面的數字查。
- **先查再放**：如果先放自己再查，`x` 會跟自己配成一對（見常見錯誤 1）。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 暴力 | O(n²) | O(1) |
| dict | O(n) | O(n) |

**一句話怎麼講**：「用 dict 記住看過的數字和位置，每個數字只看一次、查詢 O(1)，時間從 O(n²) 降到 O(n)，代價是 O(n) 的空間。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：先放自己再查**

```python
def two_sum_put_first(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        seen[x] = j
        need = target - x
        if need in seen:
            return [seen[need], j]
    return None

print(two_sum_put_first([3, 2, 4], 6), two_sum_dict([3, 2, 4], 6))
```

<!-- output -->
```text
[0, 0] [1, 2]
```
<!-- /output -->

3 先放進 dict，再查 6 - 3 = 3，查到的是自己。

**錯誤 2：排序之後回傳索引**

```python
def two_sum_sorted_wrong(nums, target):
    nums = sorted(nums)
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None

print(two_sum_sorted_wrong([3, 2, 4], 6), two_sum_dict([3, 2, 4], 6))
```

<!-- output -->
```text
[0, 2] [1, 2]
```
<!-- /output -->

排序後的索引是排好的 list 的位置，不是原本的位置。題目要索引時，不能直接排序。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：如果 list 已經排序，能不能不用額外空間？**

雙指標：一個從頭、一個從尾。和太小就把左邊往右移（換大一點的），太大就把右邊往左移：

```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None

print(two_sum_sorted([1, 3, 4, 6, 9], 10), two_sum_sorted([1, 2], 7))
```

<!-- output -->
```text
[0, 4] None
```
<!-- /output -->

時間 O(n)、空間 O(1)。這招只能用在**本來就排好**的 list。

**追問 2：只要回答「有沒有」兩個數加起來等於 target？**

不用記索引，set 就夠：

```python
def has_pair(nums, target):
    seen = set()
    for x in nums:
        if target - x in seen:
            return True
        seen.add(x)
    return False

print(has_pair([2, 7, 11, 15], 9), has_pair([3], 6))
```

<!-- output -->
```text
True False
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

### 解法

**用內建**

```python
def merge_builtin(a, b):
    return sorted(a + b)
```

**解法一：雙指標**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `sorted` 嗎？ | 可以的話一行，但沒有用到「已經排好」這個條件 | 兩版都寫 |
| 回傳新 list，還是合併進 `a`？ | LeetCode 88 是 `a` 後面留空位、原地合併，寫法不同 | 回傳新的 |
| 長度可以不一樣、可以是空的嗎？ | 迴圈結束後要處理剩下的 | 可以 |

</details>

<details>
<summary>規律與做法</summary>

- `i`、`j` 分別指向 `a`、`b` 還沒拿的第一個。
- 兩邊都還有東西時，比較 `a[i]` 和 `b[j]`，拿小的放進結果，那一邊的指標往前一格。
- 有一邊拿完就跳出迴圈，另一邊剩下的**整段**接上去（剩下的一定比結果裡的都大）。

**解法一：雙指標**

最後兩行一定只有一行真的有接東西：迴圈結束時至少有一邊已經拿完，`a[i:]` 或 `b[j:]` 是空的。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `sorted(a + b)` | O((m + n) log(m + n)) | O(m + n) |
| 雙指標 | O(m + n) | O(m + n)（結果本身） |

**一句話怎麼講**：「兩個指標各走過自己的 list 一次，每個元素只放一次，時間 O(m + n)；比接起來再排序的 O((m + n) log(m + n)) 好，因為有用到兩邊已經排好這個條件。」

> 細節：Python 的 `sorted`（Timsort）會偵測已經排好的片段，遇到「兩段已排序」的資料其實接近線性時間。面試時講一般排序的 O(n log n) 就好，被追問再補這點。

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：忘了接剩下的**

```python
def merge_forget_rest(a, b):
    result = []
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result

print(merge_forget_rest([1, 3, 5], [2, 4, 6, 8]))
```

<!-- output -->
```text
[1, 2, 3, 4, 5]
```
<!-- /output -->

`a` 拿完時 `b` 還剩 6 和 8，被丟掉了。

**錯誤 2：迴圈條件寫成 `or`**

<!-- verify: error IndexError -->

```python
def merge_or_wrong(a, b):
    result = []
    i, j = 0, 0
    while i < len(a) or j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    return result

print(merge_or_wrong([1, 3, 5], [2, 4, 6, 8]))
```

<!-- output -->
```text
IndexError: list index out of range
```
<!-- /output -->

`a` 拿完之後迴圈還在跑，`a[i]` 就超出範圍了。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：`a` 後面有足夠的空位，要原地合併進 `a`？**（LeetCode 88）

從**後面**開始放最大的，才不會蓋掉 `a` 還沒處理的數字：

```python
def merge_into_a(a, m, b, n):
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and a[i] > b[j]:
            a[k] = a[i]
            i -= 1
        else:
            a[k] = b[j]
            j -= 1
        k -= 1

a = [1, 3, 5, 0, 0, 0, 0]
merge_into_a(a, 3, [2, 4, 6, 8], 4)
print(a)
```

<!-- output -->
```text
[1, 2, 3, 4, 5, 6, 8]
```
<!-- /output -->

`b` 放完就可以停：`a` 剩下的本來就在正確的位置上。

**追問 2：合併 k 個已排序的 list？**

兩兩合併也可以，但更好的方法是用 heap 每次拿 k 個開頭裡最小的，時間 O(N log k)。Python 有 `heapq.merge` 直接做這件事：

```python
import heapq

print(list(heapq.merge([1, 4, 7], [2, 5], [0, 3, 6])))
```

<!-- output -->
```text
[0, 1, 2, 3, 4, 5, 6, 7]
```
<!-- /output -->

這屬於比較進階的內容，面試時說得出「用 heap」就夠了。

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

### 解法

**解法一：set**

```python
def missing_set(nums):
    n = len(nums) + 1
    seen = set(nums)
    for x in range(1, n + 1):
        if x not in seen:
            return x
```

**解法二：總和相減**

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

<details>
<summary>容易看錯的地方</summary>

- n 不是 `len(nums)`，是 `len(nums) + 1`（因為少了一個）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 範圍是 1 到 n，還是 0 到 n？ | LeetCode 268 是 0 到 n，公式要跟著改 | 1 到 n |
| 一定剛好少一個嗎？會有重複嗎？ | 有重複的話總和法就不能用 | 剛好少一個、沒有重複 |
| 有排序嗎？ | 有排序可以二分搜尋 | 沒有 |

</details>

<details>
<summary>規律與做法</summary>

- **set**：把 `nums` 放進 set，從 1 數到 n，第一個不在 set 裡的就是答案。
- **總和**：1 到 n 的總和是 n × (n + 1) / 2（梯形公式），減掉實際的總和就是少掉的數字。不用額外空間。
- 兩種方法的 n 都是 `len(nums) + 1`。

**解法二：總和相減**

`//` 是整數除法，結果才會是 int；n × (n + 1) 一定是偶數，所以不會有誤差。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| set | O(n) | O(n) |
| 總和 | O(n)（`sum` 要走一次） | O(1) |

**一句話怎麼講**：「用 1 到 n 的總和公式減掉實際總和，走一次就好，時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：n 寫成 `len(nums)`**

```python
def missing_wrong_n(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

print(missing_wrong_n([3, 1, 5, 2]), missing_sum([3, 1, 5, 2]))
print(missing_wrong_n([1, 2]), missing_sum([1, 2]))
```

<!-- output -->
```text
-1 4
0 3
```
<!-- /output -->

少算了 n 本身，答案整個錯；少掉的剛好是 n 時還會算出 0。

**錯誤 2：用 `/` 做除法**

```python
def missing_float(nums):
    n = len(nums) + 1
    return n * (n + 1) / 2 - sum(nums)

print(missing_float([3, 1, 5, 2]))
```

<!-- output -->
```text
4.0
```
<!-- /output -->

`/` 一定回傳 float，答案變成 `4.0`。數值上相等，但型別不對，測試用 `==` 會過、印出來卻不一樣，面試時很容易被挑出來。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：如果數字非常大，擔心總和溢位？**

Python 的 int 不會溢位，但在 Java、C++ 會。這時可以用 XOR：`a ^ a = 0`、`a ^ 0 = a`，把 1 到 n 和 `nums` 全部 XOR 起來，成對的都消掉，只剩少掉的那個：

```python
def missing_xor(nums):
    n = len(nums) + 1
    result = 0
    for x in range(1, n + 1):
        result ^= x
    for x in nums:
        result ^= x
    return result

print(missing_xor([3, 1, 5, 2]), missing_xor([2, 3]), missing_xor([]))
```

<!-- output -->
```text
4 1 1
```
<!-- /output -->

時間 O(n)、空間 O(1)，而且不會有很大的中間值。

**追問 2：範圍改成 0 到 n（LeetCode 268）？**

這時 `nums` 有 n 個數字，n 就是 `len(nums)`，總和公式一樣：

```python
def missing_zero_to_n(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

print(missing_zero_to_n([3, 0, 1]), missing_zero_to_n([0, 1]))
```

<!-- output -->
```text
2 2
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

### 解法

**解法一：建新 list**

```python
def move_zeros_new_list(nums):
    result = [x for x in nums if x != 0]
    return result + [0] * (len(nums) - len(result))
```

**解法二：原地修改，雙指標**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 原地修改，還是回傳新 list？ | 原地修改要用雙指標，難度不同 | 兩版都寫，原地修改回傳 `None` |
| 非零數字的順序要保留嗎？ | 不用保留的話，左右交換就好 | 要保留 |

</details>

<details>
<summary>規律與做法</summary>

- **新 list**：先挑出非零的，再補 0。
- **原地（雙指標）**：
  - `fast` 從頭掃到尾，看每一格。
  - `slow` 是下一個非零要放的位置，`slow` 左邊全是處理好的非零數字。
  - `nums[fast]` 不是 0：和 `nums[slow]` 交換，`slow` 往前一格。
  - 用**交換**而不是覆寫：被換到後面的一定是 0（或是自己），掃完 0 自然都在後面。

**解法二：原地修改，雙指標**

原地修改的函式沒有 `return`，呼叫完看原本的 list：

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 新 list | O(n) | O(n) |
| 原地雙指標 | O(n) | O(1) |

**一句話怎麼講**：「快指標掃過每一格，慢指標記住下一個非零要放的位置，遇到非零就交換，走一次 O(n)、原地 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：覆寫但忘了補 0**

```python
def move_zeros_overwrite_wrong(nums):
    slow = 0
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow] = nums[fast]
            slow += 1

nums = [0, 1, 0, 3, 12]
move_zeros_overwrite_wrong(nums)
print(nums)
```

<!-- output -->
```text
[1, 3, 12, 3, 12]
```
<!-- /output -->

用覆寫的話，非零的都搬到前面了，但後面還是舊的值。要在迴圈後面再補一段：把 `slow` 之後全部設成 0。

**錯誤 2：以為原地修改的函式會回傳結果**

```python
nums = [0, 1, 0, 3, 12]
result = move_zeros_in_place(nums)
print(result)
```

<!-- output -->
```text
None
```
<!-- /output -->

跟 `list.sort()` 一樣，原地修改的慣例是回傳 `None`。要結果就看 `nums`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：有沒有一行的寫法？**

`sorted` 是**穩定排序**（一樣大的保持原本順序），用「是不是 0」當排序的 key，`False`（非零）排在 `True`（零）前面：

```python
nums = [0, 1, 0, 3, 12]
print(sorted(nums, key=lambda x: x == 0))
```

<!-- output -->
```text
[1, 3, 12, 0, 0]
```
<!-- /output -->

時間 O(n log n)，比雙指標慢，但可以當作「用內建」的版本提出來。

**追問 2：改成把 0 移到最前面？**

從右往左掃，`slow` 從最後一格開始：

```python
def move_zeros_to_front(nums):
    slow = len(nums) - 1
    for fast in range(len(nums) - 1, -1, -1):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow -= 1

nums = [1, 0, 3, 0, 12]
move_zeros_to_front(nums)
print(nums)
```

<!-- output -->
```text
[0, 0, 1, 3, 12]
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

### 解法

**用內建：`Counter`**

```python
from collections import Counter

def most_frequent_builtin(nums):
    if not nums:
        return None
    return Counter(nums).most_common(1)[0][0]
```

**解法一：暴力**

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

**解法二：dict 計數**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 同樣多次時回傳哪一個？ | 不同寫法同票時的結果不同 | 最先出現的 |
| 空 list 回傳什麼？ | | `None` |
| 可以用 `Counter` 嗎？ | 可以的話兩行就好 | 兩版都寫 |

</details>

<details>
<summary>規律與做法</summary>

- **暴力**：對每個元素都用 `count` 數一次，O(n²)。
- **dict 計數**：走一次，`counts[x] = counts.get(x, 0) + 1`；再走一次 dict 找次數最大的。dict 保留放進去的順序，所以第二次走訪的順序就是「第一次出現」的順序。
- **同票**：比較時用 `>` 而不是 `>=`，先出現的才不會被後面的蓋掉。

**用內建：`Counter`**

`most_common(1)` 回傳 `[(元素, 次數)]`，所以要取 `[0][0]`。同票時它會保留先放進去的那個。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 暴力 `count` | O(n²) | O(1) |
| dict 計數 | O(n) | O(k)，k 是不同元素的個數 |
| `Counter` | O(n) | O(k) |

**一句話怎麼講**：「先用 dict 計數走一次，再走一次 dict 找最大，兩次都是 O(n)，空間是不同元素的個數。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：同票時用 `>=`**

```python
def most_frequent_ge_wrong(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    best = None
    best_count = 0
    for x, c in counts.items():
        if c >= best_count:
            best = x
            best_count = c
    return best

print(most_frequent_ge_wrong([2, 1, 1, 2]), most_frequent_dict([2, 1, 1, 2]))
```

<!-- output -->
```text
1 2
```
<!-- /output -->

`>=` 讓後面同票的蓋掉前面的。沒有對錯，但要跟面試官說好的規則一致。

**錯誤 2：直接 `+= 1`，沒有初始值**

<!-- verify: error KeyError -->

```python
def count_no_default(nums):
    counts = {}
    for x in nums:
        counts[x] += 1
    return counts

print(count_no_default([1, 3, 1]))
```

<!-- output -->
```text
KeyError: 1
```
<!-- /output -->

第一次看到的 key 還不在 dict 裡。用 `counts.get(x, 0) + 1`，或是先 `if x not in counts: counts[x] = 0`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：找出現次數前 k 名？**

`Counter.most_common(k)`；不能用內建的話，計數之後依次數排序：

```python
def top_k(nums, k):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    ordered = sorted(counts, key=lambda x: counts[x], reverse=True)
    return ordered[:k]

print(top_k([1, 3, 2, 3, 1, 3, 4], 2))
print(Counter([1, 3, 2, 3, 1, 3, 4]).most_common(2))
```

<!-- output -->
```text
[3, 1]
[(3, 3), (1, 2)]
```
<!-- /output -->

排序是 O(k log k)，k 是不同元素的個數。

**追問 2：可以用 `max` 一行寫完嗎？**

`max` 可以給 `key`，同票時回傳第一個遇到的：

```python
counts = {2: 2, 1: 2, 3: 1}
print(max(counts, key=counts.get))
```

<!-- output -->
```text
2
```
<!-- /output -->

`counts.get` 當 key，等於「用次數比大小」。

</details>

---

## 5.9 反轉陣列【常考】

<!-- solution: ch05_09_reverse_array -->

> 練習：[`practice/ch05_09_reverse_array.py`](practice/ch05_09_reverse_array.py) · 自我檢查：`python3 scripts/check.py ch05_09`

### 題目

把 list 前後顛倒。常見的要求是**不用內建、原地修改**。

| 輸入 | 輸出 |
|---|---|
| `[1, 2, 3, 4, 5]` | `[5, 4, 3, 2, 1]` |
| `[1, 2]` | `[2, 1]` |
| `[]` | `[]` |

### 解法

**用內建：切片**

```python
def reverse_array_builtin(nums):
    return nums[::-1]
```

**不用內建：原地，左右交換**

```python
def reverse_array_in_place(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
```

```python
nums = [1, 2, 3, 4, 5]
print(reverse_array_builtin(nums), nums)
print(reverse_array_in_place(nums), nums)
```

<!-- output -->
```text
[5, 4, 3, 2, 1] [1, 2, 3, 4, 5]
None [5, 4, 3, 2, 1]
```
<!-- /output -->

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `[::-1]`、`reverse()`、`reversed()` 嗎？ | 可以的話一行就好 | 兩版都寫 |
| 原地修改，還是回傳新的？ | `[::-1]` 是新的，`reverse()` 是原地 | 不用內建的版本原地修改 |

三個內建的差別：

| 寫法 | 原本的 list | 回傳 |
|---|---|---|
| `nums[::-1]` | 不變 | 新的 list |
| `nums.reverse()` | 被反轉 | `None` |
| `reversed(nums)` | 不變 | iterator，要 `list(...)` 才是 list |

</details>

<details>
<summary>規律與做法</summary>

- `left` 從頭、`right` 從尾開始。
- 交換 `nums[left]`、`nums[right]`，然後 `left` 往右、`right` 往左。
- `left < right` 時才換；兩個碰到或交錯就停。換的次數是 n // 2。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| `nums[::-1]` | O(n) | O(n)（新的 list） |
| 原地交換 | O(n)（交換 n / 2 次） | O(1) |

**一句話怎麼講**：「左右兩個指標往中間交換，只走一半，時間 O(n)，原地做所以空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：走完整個 list**

```python
def reverse_full_wrong(nums):
    n = len(nums)
    for i in range(n):
        nums[i], nums[n - 1 - i] = nums[n - 1 - i], nums[i]

nums = [1, 2, 3, 4, 5]
reverse_full_wrong(nums)
print(nums)
```

<!-- output -->
```text
[1, 2, 3, 4, 5]
```
<!-- /output -->

前半段換過去，後半段又換回來，等於反轉了兩次，回到原樣。`range(n // 2)` 才對。

**錯誤 2：接 `reverse()` 的回傳值**

```python
nums = [1, 2, 3]
result = nums.reverse()
print(result, nums)
```

<!-- output -->
```text
None [3, 2, 1]
```
<!-- /output -->

`reverse()` 原地修改、回傳 `None`。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：把 list 往右旋轉 k 步？**（`[1, 2, 3, 4, 5]`，k = 2 → `[4, 5, 1, 2, 3]`）

反轉三次：整個反轉，再分別反轉前 k 個和後面的。先把反轉寫成可以指定範圍的版本：

```python
def reverse_range(nums, left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

def rotate_right(nums, k):
    n = len(nums)
    k = k % n
    reverse_range(nums, 0, n - 1)
    reverse_range(nums, 0, k - 1)
    reverse_range(nums, k, n - 1)

nums = [1, 2, 3, 4, 5]
rotate_right(nums, 2)
print(nums)
```

<!-- output -->
```text
[4, 5, 1, 2, 3]
```
<!-- /output -->

`k % n` 處理 k 比長度大的情況。時間 O(n)、空間 O(1)。可以用內建的話，`nums[-k:] + nums[:-k]` 最直接。

**追問 2：可以用 `for` 迴圈寫嗎？**

可以，只跑前一半：

```python
def reverse_with_for(nums):
    n = len(nums)
    for i in range(n // 2):
        nums[i], nums[n - 1 - i] = nums[n - 1 - i], nums[i]

nums = [1, 2, 3, 4, 5]
reverse_with_for(nums)
print(nums)
```

<!-- output -->
```text
[5, 4, 3, 2, 1]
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

### 解法

**解法一：暴力**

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

**解法二：Kadane**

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以一個都不選（答案是 0）嗎？ | 全負數時答案不同 | 至少選一個 |
| 回傳總和，還是那一段的位置？ | 要位置的話要多記起點 | 總和 |

</details>

<details>
<summary>規律與做法</summary>

- **暴力**：每個起點往右一路加，記住看過最大的和，O(n²)。
- **Kadane**：`current` = 「以目前這一格結尾」的最大和。到了 `x` 只有兩個選擇：
  - 接在前面那段後面：`current + x`。
  - 從自己重新開始：`x`。
  - 取比較大的。等於說：**前面累積的和如果是負的，就丟掉**。
- `best` 記住所有 `current` 裡最大的，初始值用 `nums[0]`，全負數才會對。

</details>

<details>
<summary>複雜度</summary>

暴力 O(n²)；Kadane 走一次，時間 O(n)、空間 O(1)。

**一句話怎麼講**：「每一格只決定要接在前面還是重新開始，走一次 O(n)、只用兩個變數 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤：`best` 從 0 開始**

```python
def max_subarray_zero_wrong(nums):
    best = 0
    current = 0
    for x in nums:
        current = max(x, current + x)
        best = max(best, current)
    return best

print(max_subarray_zero_wrong([-3, -1, -2]), max_subarray_kadane([-3, -1, -2]))
```

<!-- output -->
```text
0 -1
```
<!-- /output -->

全負數時回傳 0，等於「一個都不選」，跟題目的「至少選一個」不符。

</details>

<details>
<summary>追問與變化題</summary>

**追問：要回傳那一段的起點和終點？**

重新開始的時候記下起點，更新 `best` 的時候記下這一段：

```python
def max_subarray_range(nums):
    best = nums[0]
    best_range = (0, 0)
    current = 0
    start = 0
    for i, x in enumerate(nums):
        if current + x < x:
            current = x
            start = i
        else:
            current = current + x
        if current > best:
            best = current
            best_range = (start, i)
    return best, best_range

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
total, (s, e) = max_subarray_range(nums)
print(total, (s, e), nums[s:e + 1])
```

<!-- output -->
```text
6 (3, 6) [4, -1, 2, 1]
```
<!-- /output -->

</details>

---

## 5.11 買賣股票的最佳時機【常考】

<!-- solution: ch05_11_best_time_to_buy_sell_stock -->

> 練習：[`practice/ch05_11_best_time_to_buy_sell_stock.py`](practice/ch05_11_best_time_to_buy_sell_stock.py) · 自我檢查：`python3 scripts/check.py ch05_11`

### 題目

`prices[i]` 是第 i 天的股價。只能買一次、賣一次，而且要先買才能賣。回傳最多能賺多少；怎麼買賣都賺不到錢就回傳 0。（LeetCode 121）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[7, 1, 5, 3, 6, 4]` | `5` | 用 1 買、用 6 賣 |
| `[7, 6, 4, 3, 1]` | `0` | 一路跌，不買 |
| `[]` | `0` | |

### 解法

**最直覺：每一天買、之後的每一天賣，全部試過**

```python
def max_profit_brute(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best
```

**解法：走一次，記住到今天為止的最低價**（面試的主解）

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

<details>
<summary>容易看錯的地方</summary>

- 要**先買後賣**：不是「最高價減最低價」，最高價出現在最低價前面時不能這樣賣（見錯誤 1）。
- 賺不到錢時回傳 0，不是負數。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 只能買賣一次，還是可以很多次？ | 很多次是另一題（追問 1） | 一次 |
| 賺不到錢回傳什麼？ | 0 還是最少的虧損 | 0 |
| 同一天買賣算嗎？ | 算的話利潤是 0，不影響答案 | 算 |
| 空的 list、只有一天？ | 沒辦法買賣 | 回傳 0 |

</details>

<details>
<summary>規律與做法</summary>

- 如果今天賣，最好的買點一定是「今天以前最便宜的那天」。所以走一次，邊走邊記住目前看過的最低價 `lowest`，今天賣的利潤就是 `p - lowest`，再跟目前最好的 `best` 比。
- 先更新 `lowest` 再算利潤也沒關係：今天就是最低價時，算出來的利潤是 0，不會比 `best` 大。
- 這就是陣列題的老套路：把「兩層迴圈試每一對」換成「走一次，邊走邊記住某個東西」。

**解法：走一次，記住到今天為止的最低價**（面試的主解）

`float("inf")` 是無限大，任何價格都比它小，第一天一定會更新 `lowest`；空的 list 也不用特別處理，直接回傳 0。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 兩層迴圈 | O(n²) | O(1) |
| 記住最低價 | O(n) | O(1) |

**一句話怎麼講**：「每一天只看一次，記住目前的最低價和最大利潤兩個變數，時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：最高價減最低價**

```python
def max_profit_max_minus_min(prices):
    return max(prices) - min(prices)

print(max_profit_max_minus_min([7, 1, 5, 3, 6, 4]), max_profit([7, 1, 5, 3, 6, 4]))
print(max_profit_max_minus_min([7, 6, 4, 3, 1]), max_profit([7, 6, 4, 3, 1]))
```

<!-- output -->
```text
6 5
6 0
```
<!-- /output -->

最高價 7 在最低價 1 前面，不能先用 1 買、再回到第一天用 7 賣。一路跌的時候還會算出正的利潤。

**錯誤 2：最低價從 0 開始**

```python
def max_profit_low_zero(prices):
    lowest = 0
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best

print(max_profit_low_zero([7, 1, 5, 3, 6, 4]), max_profit([7, 1, 5, 3, 6, 4]))
```

<!-- output -->
```text
7 5
```
<!-- /output -->

股價都比 0 大，`lowest` 永遠是 0，算出來的是「最高價」。初始值要用 `float("inf")` 或第一天的價格，跟 5.1 找最小值是同一個坑。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：可以買賣很多次（同一時間只能持有一股）？**（LeetCode 122）

只要明天比今天貴，就今天買、明天賣，把所有上漲的差價加起來：

```python
def max_profit_many(prices):
    total = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            total += prices[i] - prices[i - 1]
    return total

print(max_profit_many([7, 1, 5, 3, 6, 4]), max_profit_many([1, 2, 3, 4, 5]))
```

<!-- output -->
```text
7 4
```
<!-- /output -->

**追問 2：跟 5.10 最大連續子陣列和有什麼關係？**

把每天的漲跌算出來（今天減昨天），「第 i 天買、第 j 天賣的利潤」剛好是這段漲跌的總和。所以這題就是漲跌陣列的最大連續子陣列和，再跟 0 取大的：

```python
def max_profit_kadane(prices):
    best = 0
    current = 0
    for i in range(1, len(prices)):
        diff = prices[i] - prices[i - 1]
        current = max(diff, current + diff)
        best = max(best, current)
    return best

print(max_profit_kadane([7, 1, 5, 3, 6, 4]), max_profit_kadane([7, 6, 4, 3, 1]))
```

<!-- output -->
```text
5 0
```
<!-- /output -->

</details>

---

## 5.12 三數之和【加分】

<!-- solution: ch05_12_three_sum -->

> 練習：[`practice/ch05_12_three_sum.py`](practice/ch05_12_three_sum.py) · 自我檢查：`python3 scripts/check.py ch05_12`

### 題目

找出 `nums` 裡所有「三個數加起來是 0」的組合。每個組合由小到大排好，組合之間不能重複，整個答案也由小到大排好。（LeetCode 15）

| 輸入 | 輸出 |
|---|---|
| `[-1, 0, 1, 2, -1, -4]` | `[[-1, -1, 2], [-1, 0, 1]]` |
| `[0, 1, 1]` | `[]` |
| `[0, 0, 0, 0]` | `[[0, 0, 0]]` |

### 解法

**最直覺：三層迴圈，用 set 去掉重複**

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

**解法：排序後固定一個，另外兩個用左右雙指標**（面試的主解）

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

<details>
<summary>容易看錯的地方</summary>

- 要的是**數值**的組合，不是 index；而且同樣的組合只能出現一次，`[-1, 0, 1, 2, -1, -4]` 裡有兩個 -1，但 `[-1, 0, 1]` 只算一次。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 回傳數值還是 index？ | index 的話不能排序（會打亂位置） | 數值 |
| 答案的順序有要求嗎？ | 自己寫測試時要固定 | 每組由小到大、整體也由小到大 |
| 可以改輸入的 list 嗎？ | 排序會改到原本的 list | 不改，用 `sorted` 排一份新的 |
| 數字不到三個呢？ | 沒有組合 | 回傳 `[]` |

</details>

<details>
<summary>規律與做法</summary>

- 排好序之後，固定第一個數 `nums[i]`，剩下就是「在 `i` 右邊找兩個數，加起來等於 `-nums[i]`」，跟 [5.4 兩數之和](#54-兩數之和常考) 一樣；因為排好序了，可以用左右雙指標：總和太小就 `left` 右移，太大就 `right` 左移。
- 去掉重複：
  - 第一個數跟前一個一樣（`nums[i] == nums[i - 1]`）就跳過，它能找到的組合前一個都找過了。
  - 找到一組之後，`left` 繼續往右跳過一樣的數字，才不會用同一個數字再湊出同一組。
- 最直覺的三層迴圈是 O(n³)，靠 set 去重複；排序加雙指標是 O(n²)。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 三層迴圈 + set | O(n³) | O(答案的組數) |
| 排序 + 雙指標 | O(n²)（排序的 O(n log n) 比較小） | O(n)（排好的那份 list） |

**一句話怎麼講**：「外層固定一個數跑 n 次，裡面雙指標走一次 O(n)，總共 O(n²)；排序 O(n log n) 被蓋過去。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：第一個數沒有跳過重複**

```python
def three_sum_dup_first(nums):
    nums = sorted(nums)
    result = []
    n = len(nums)
    for i in range(n - 2):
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

print(three_sum_dup_first([-1, 0, 1, 2, -1, -4]))
```

<!-- output -->
```text
[[-1, -1, 2], [-1, 0, 1], [-1, 0, 1]]
```
<!-- /output -->

兩個 -1 都當過第一個數，第二個 -1 又找到一次 `[-1, 0, 1]`。

**錯誤 2：找到一組後沒有跳過一樣的 `left`**

```python
def three_sum_dup_left(nums):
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
    return result

print(three_sum_dup_left([-2, 0, 0, 2, 2]))
```

<!-- output -->
```text
[[-2, 0, 2], [-2, 0, 2]]
```
<!-- /output -->

`[-2, 0, 2]` 被兩個 0 各湊出一次。

**錯誤 3：沒排序就用雙指標**

```python
def three_sum_unsorted(nums):
    result = []
    n = len(nums)
    for i in range(n - 2):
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
    return result

print(three_sum_unsorted([-1, 0, 1, 2, -1, -4]), three_sum([-1, 0, 1, 2, -1, -4]))
```

<!-- output -->
```text
[] [[-1, -1, 2], [-1, 0, 1]]
```
<!-- /output -->

雙指標靠的是「左邊比較小、右邊比較大」：總和太小就讓 `left` 右移變大。沒排序時右移不一定變大，指標的方向沒有道理，這個例子兩組都漏掉了。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：找三個數的和最接近 target（LeetCode 16）？**

一樣排序加雙指標，只是每算出一個總和就跟目前最接近的比：

```python
def three_sum_closest(nums, target):
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if abs(total - target) < abs(best - target):
                best = total
            if total < target:
                left += 1
            elif total > target:
                right -= 1
            else:
                return total
    return best

print(three_sum_closest([-1, 2, 1, -4], 1), three_sum_closest([0, 0, 0], 1))
```

<!-- output -->
```text
2 0
```
<!-- /output -->

**追問 2：為什麼不像 5.4 一樣用 dict？**

也可以：固定第一個數，剩下用 5.4 的 dict 找兩數之和，一樣是 O(n²)。但去重複比較麻煩，要另外用 set 收集排好的組合；排序加雙指標的寫法，重複的數字排在一起，跳過就好，也不用額外的 dict。

</details>
