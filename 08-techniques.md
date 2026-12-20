# 第 8 章 常用的資料結構手法【常考】

> **一句話重點**：看到「出現幾次」想 **dict 計數**；看到「有沒有出現過、重複」想 **set**；看到「已排序、頭尾比較、原地修改」想 **雙指標**；看到「連續的一段、長度 k、最長或最短的子陣列、子字串」想 **滑動視窗**。四個手法做的都是同一件事：把「兩層迴圈一個一個比」的 O(n²)，換成「走一次就好」的 O(n)。

前面幾章的題目，很多「改進版」其實都是前三招，這章把它們整理成「看到什麼字眼 → 用哪一招」，面試卡住時可以拿來對照。滑動視窗前面沒出現過，所以 8.5、8.6 附了兩題完整的題目。看到「配對、後開的要先關」想到的 stack，在[第 10 章](10-stack-queue.md)。

| # | 手法 | 看到這些字眼 | 一句話 |
|---|---|---|---|
| 8.1 | [用字典計數](#81-用字典計數常考) | 出現幾次、頻率、最多、字母組成一樣 | `counts[x] = counts.get(x, 0) + 1`，走一次就數完 |
| 8.2 | [用集合判斷有沒有出現過](#82-用集合判斷有沒有出現過常考) | 有沒有出現過、重複、去重、缺少哪個 | `x in set` 是 O(1)，`x in list` 是 O(n) |
| 8.3 | [雙指標](#83-雙指標常考) | 已排序、頭尾、回文、反轉、原地、合併 | 兩個 index 一起走，每一步至少有一個往前，總共 O(n) |
| 8.4 | [滑動視窗](#84-滑動視窗常考) | 連續的一段、長度 k、最長或最短的子陣列、子字串 | 右邊加進來、左邊移出去，每個元素進出視窗各一次，O(n) |

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 8.5 | [長度 k 的子陣列最大和](#85-長度-k-的子陣列最大和常考) | 【常考】 | 先算第一個視窗，之後每次加上新進來的、減掉剛離開的；初始值用第一個視窗，不用 0 |
| 8.6 | [最長不重複子字串](#86-最長不重複子字串常考) | 【常考】 | 右邊一直擴張，遇到重複就從左邊移出到不重複；dict 版 `left = max(left, last[ch] + 1)` |

---

## 8.1 用字典計數【常考】

### 這個手法是什麼

dict 的 **key 是東西、value 是它出現的次數**。走過一次資料，每看到一個就把它的次數加 1：

```python
counts = {}
for word in ["apple", "bee", "apple", "cat", "bee", "apple"]:
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

<!-- output -->
```text
{'apple': 3, 'bee': 2, 'cat': 1}
```
<!-- /output -->

`counts.get(word, 0)`：有這個 key 就拿它的值，沒有就當成 0。這一行同時處理了「第一次看到」和「之前看過」兩種情況。

內建的 `collections.Counter` 做的是同一件事（面試時先問能不能用）：

```python
from collections import Counter

counts = Counter(["apple", "bee", "apple", "cat", "bee", "apple"])
print(counts)
print(counts.most_common(1), counts["dog"])
```

<!-- output -->
```text
Counter({'apple': 3, 'bee': 2, 'cat': 1})
[('apple', 3)] 0
```
<!-- /output -->

`Counter` 查不存在的 key 會回傳 0，不會報錯；`most_common(1)` 直接拿出現最多的那一個。

| 寫法 | 什麼時候用 |
|---|---|
| `counts[x] = counts.get(x, 0) + 1` | 面試最常用，不用 import，一行搞定 |
| `if x in counts: counts[x] += 1` / `else: counts[x] = 1` | 最白話，講解時好懂，但比較長 |
| `Counter(items)` | 可以用內建時最快，還有 `most_common` |

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「出現幾次」「頻率」「統計」 | 直接計數 |
| 「出現最多 / 最少的」 | 先計數，再找次數最大的 key |
| 「兩個字串的字母組成一樣嗎」「重排」 | 一邊加、一邊扣，最後全部歸零 |
| 「第一個只出現一次的」 | 先整串計數，再照原本順序找次數是 1 的 |
| 「找另一半」「之前有沒有看過某個值、它在哪」 | dict 存「值 → index」（不是次數，但一樣是 dict 查表） |

### 前面用到的題目

| 題目 | 怎麼用 dict |
|---|---|
| [5.3 統計每個字元出現次數](05-strings.md#53-統計每個字元出現次數常考) | `char_count_dict`：最原始的計數 |
| [5.4 判斷兩個字串是否為相同字母重排](05-strings.md#54-判斷兩個字串是否為相同字母重排常考) | `is_anagram_count`：用第一個字串加、第二個字串扣 |
| [5.5 找第一個不重複的字元](05-strings.md#55-找第一個不重複的字元常考) | `first_unique_count`：先數完，第二次走訪找次數是 1 的 |
| [6.8 找出現最多次的元素](06-arrays.md#68-找出現最多次的元素常考) | `most_frequent_dict`：數完再找最大的次數 |
| [6.4 兩數之和](06-arrays.md#64-兩數之和常考) | `two_sum_dict`：dict 存「看過的數字 → index」，查 `target - x` 在不在 |
| [3.1 爬樓梯](03-recursion.md#31-爬樓梯必考) | `climb_memo`：dict 當備忘錄，存「n → 答案」 |

### 常見的坑

**坑 1：直接 `+= 1`，第一次看到的 key 還不存在**

<!-- verify: error KeyError -->

```python
counts = {}
for word in ["apple", "bee", "apple"]:
    counts[word] += 1
print(counts)
```

<!-- output -->
```text
KeyError: 'apple'
```
<!-- /output -->

`counts[word] += 1` 要先讀出 `counts[word]`，第一次看到 `"apple"` 時還沒有這個 key。用 `get(word, 0)`、先判斷 `in`，或用 `Counter` / `defaultdict(int)`。

**坑 2：用 `max(counts)` 找出現最多的**

```python
counts = {"apple": 3, "bee": 2, "cat": 1}
print(max(counts))
print(max(counts, key=counts.get))
```

<!-- output -->
```text
cat
apple
```
<!-- /output -->

對 dict 用 `max` 比的是 **key**（字串照字母順序，`"cat"` 最大），不是次數。要比次數得加 `key=counts.get`，或自己走一次 `items()` 找。

### 一句話怎麼講

「我用一個 dict 記每個元素出現的次數，走一次就數完，時間 O(n)，空間是不同元素的個數。」

---

## 8.2 用集合判斷有沒有出現過【常考】

### 這個手法是什麼

set 只記「有沒有」，不記次數也不記順序；換來的是**查詢很快**：`x in set` 平均 O(1)，`x in list` 要從頭比到尾，是 O(n)。邊走邊把看過的東西放進 set，就能馬上知道「這個之前出現過嗎」：

```python
def first_repeat(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return x
        seen.add(x)
    return None

print(first_repeat([3, 1, 4, 1, 5]), first_repeat([1, 2, 3]))
```

<!-- output -->
```text
1 None
```
<!-- /output -->

如果把 `seen` 換成 list，答案一樣，但每次 `x in seen` 都要掃一遍，整體變成 O(n²)。

| 操作 | list | set |
|---|---|---|
| `x in 容器` | O(n) | O(1)（平均） |
| 加入 | `append`，O(1) | `add`，O(1) |
| 保留順序 | 會 | 不會 |
| 可以有重複 | 可以 | 不行（自動去重） |

兩個 set 之間還可以直接算交集、聯集、差集：

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a & b, a | b, a - b)
```

<!-- output -->
```text
{3, 4} {1, 2, 3, 4, 5} {1, 2}
```
<!-- /output -->

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「有沒有重複」「第一個重複的」 | 邊走邊查 `seen` |
| 「去除重複」 | `seen` 決定要不要放進答案（要保留順序就不能直接 `set(nums)`） |
| 「1 到 n 缺了哪一個」 | 全部放進 set，再從 1 數到 n 看誰不在 |
| 「兩個 list 共同的元素」 | 交集 `a & b` |
| 「某些位置不能走」「黑名單」 | 把禁止的放進 set，每一步查一下 |

### 前面用到的題目

| 題目 | 怎麼用 set |
|---|---|
| [6.3 去除重複但保留順序](06-arrays.md#63-去除重複但保留順序常考) | `dedupe_set`：`seen` 記看過的，第一次看到才放進答案 |
| [6.6 找出缺少的數字](06-arrays.md#66-找出缺少的數字常考) | `missing_set`：`set(nums)` 之後從 1 數到 n |
| [6.2 找第二大的數](06-arrays.md#62-找第二大的數常考) | `second_largest_sort`：先 `set(nums)` 去掉重複，再排序 |
| [3.1 爬樓梯](03-recursion.md#31-爬樓梯必考) 的變化 2 | 壞掉的階放進 `broken` set，`i in broken` 是 O(1) |
| [6.4 兩數之和](06-arrays.md#64-兩數之和常考) | 只要知道「另一半有沒有出現過」用 set 就夠；題目要回傳 index，所以改用 dict 存位置 |

### 常見的坑

**坑 1：用 `set()` 去重，順序跑掉了**

```python
nums = [3, 1, 3, 2]
print(list(set(nums)))
```

<!-- output -->
```text
[1, 2, 3]
```
<!-- /output -->

原本的順序是 3、1、2，set 之後變了。set 本身沒有順序（小整數剛好會照大小排，字串則是每次執行都可能不一樣），題目要「保留順序」時要用 `seen` + 結果 list，或 `dict.fromkeys(nums)`。

**坑 2：`{}` 是空 dict，不是空 set**

```python
print(type({}), type(set()))
```

<!-- output -->
```text
<class 'dict'> <class 'set'>
```
<!-- /output -->

**坑 3：list 不能放進 set**

<!-- verify: error TypeError -->

```python
seen = set()
seen.add((1, 2))
print(seen)
seen.add([1, 2])
```

<!-- output -->
```text
{(1, 2)}
TypeError: unhashable type: 'list'
```
<!-- /output -->

set 和 dict 的 key 都要是**不可變**的（可以 hash）。要記「看過這一組」時，把 list 轉成 tuple。

### 一句話怎麼講

「我用一個 set 記看過的元素，查詢是 O(1)，所以整體走一次是 O(n)；如果用 list 查，每次要 O(n)，整體會變成 O(n²)。」

---

## 8.3 雙指標【常考】

### 這個手法是什麼

用**兩個 index** 一起在資料上移動，每一步至少有一個往前走，所以總共最多走 n 步，O(n)。它通常是用來取代「兩層迴圈把每一對都試一次」的 O(n²)。

常見的有四種形狀：

| 形狀 | 怎麼走 | 例子 |
|---|---|---|
| 左右夾擠 | `left` 從頭、`right` 從尾，往中間靠 | 反轉、回文、已排序陣列找兩數和 |
| 同向快慢 | `fast` 往前掃，`slow` 停在「下一個要放的位置」 | 把零移到最後、原地去重 |
| 兩個序列各一個 | `i` 走 `a`、`j` 走 `b`，每次移動比較小的那邊 | 合併兩個已排序的陣列 |
| 搜尋範圍的兩端 | `lo`、`hi` 每次砍掉一半 | 二分搜尋 |

例子：**已排序**的陣列裡找兩個數，加起來等於 `target`。兩層迴圈要 O(n²)；左右夾擠只要 O(n)：

```python
def pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None

print(pair_with_sum([1, 3, 4, 6, 9], 10), pair_with_sum([1, 3, 4, 6, 9], 2))
```

<!-- output -->
```text
(0, 4) None
```
<!-- /output -->

為什麼可以這樣移：總和太小時，`right` 已經是最大的了，`left` 配任何數都不夠，只能把 `left` 往右換大一點的；太大時同理把 `right` 往左。**這個推理靠的是「已排序」**，沒排序就不能用。

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「反轉」「回文」「頭尾比較」 | 左右夾擠 |
| 「已排序」「找兩個數」 | 左右夾擠（或二分搜尋） |
| 「原地修改」「不能開新陣列」「O(1) 額外空間」 | 同向快慢 |
| 「合併兩個已排序的」 | 兩個序列各一個指標 |
| 「連續的一段」「一段一段處理」 | 一個指著段的開頭、一個往右找段的結尾 |

### 前面用到的題目

| 題目 | 形狀 | 指標 |
|---|---|---|
| [5.1 反轉字串](05-strings.md#51-反轉字串常考) | 左右夾擠 | `reverse_two_pointers`：`left`、`right` 交換後往中間走 |
| [5.2 判斷回文](05-strings.md#52-判斷回文常考) | 左右夾擠 | `is_palindrome_two_pointers`：兩端字元不一樣就 False |
| [6.9 反轉陣列](06-arrays.md#69-反轉陣列常考) | 左右夾擠 | `reverse_array_in_place`：原地交換 |
| [6.7 把零移到最後](06-arrays.md#67-把零移到最後常考) | 同向快慢 | `move_zeros_in_place`：`slow` 是下一個非零要放的位置 |
| [6.5 合併兩個已排序的陣列](06-arrays.md#65-合併兩個已排序的陣列常考) | 兩個序列各一個 | `merge_two_pointers`：每次拿 `a[i]`、`b[j]` 比較小的 |
| [5.8 字串壓縮](05-strings.md#58-字串壓縮加分) | 一段一段 | `compress_list`：`i` 指著一段的開頭，`j` 找到這段的結尾 |
| [7.2 二分搜尋](07-search-sort.md#72-二分搜尋常考) | 搜尋範圍的兩端 | `lo`、`hi` 夾住還可能的範圍 |

### 常見的坑

**坑：左右夾擠寫成 `left <= right`**

```python
def pair_with_sum_le(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None

nums = [1, 3, 4, 6, 9]
print(pair_with_sum_le(nums, 8))
print([(i, j) for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[i] + nums[j] == 8])
```

<!-- output -->
```text
(2, 2)
[]
```
<!-- /output -->

第二行把每一對不同位置都試過，沒有任何一對加起來是 8，正確答案是 `None`。`left == right` 時兩個指標指向**同一個數字**，等於把 4 用了兩次（4 + 4 = 8）。找「兩個不同位置」用 `<`；反轉時用 `<` 也剛好，中間那一個不用跟自己交換。

### 一句話怎麼講

「我用兩個指標，一個從頭、一個從尾往中間走，每一步至少移動一個，所以總共 O(n)，而且不需要額外空間。」

---

## 8.4 滑動視窗【常考】

### 這個手法是什麼

「視窗」是 list 或字串裡**連續的一段**，用兩個 index 夾住：左邊界 `left`、右邊界 `right`。題目問的是「某一段」的和、長度、裡面有什麼時，不要每一段都重新算一次，而是讓視窗**往右滑**：右邊加進一個、左邊移出一個，只處理進出的那兩個元素。每個元素最多進視窗一次、出視窗一次，所以總共 O(n)。

它其實是同向雙指標（8.3）的一種：`left`、`right` 都只往右走，差別是兩個指標中間夾的這一段就是答案要看的東西。

| 形狀 | 怎麼動 | 例子 |
|---|---|---|
| 固定長度 | 視窗大小固定是 k：右邊加進一個，同時左邊移出一個 | 長度 k 的子陣列最大和、每 k 個的平均 |
| 長度會變 | `right` 一格一格往右擴張；視窗不合規定時，`left` 往右縮到合規定為止，再更新答案 | 最長不重複子字串、和至少是 target 的最短子陣列 |

固定長度的例子：長度 3 的視窗在 `[1, 3, 2, 6, 4]` 上滑動，每次只加新進來的、減掉剛離開的：

```python
nums = [1, 3, 2, 6, 4]
k = 3
window = sum(nums[:k])
print(nums[:k], window)
for right in range(k, len(nums)):
    window += nums[right] - nums[right - k]
    print(nums[right - k + 1:right + 1], window)
```

<!-- output -->
```text
[1, 3, 2] 6
[3, 2, 6] 11
[2, 6, 4] 12
```
<!-- /output -->

長度會變的視窗，骨架都長這樣：

- `for right in range(len(s))`：把 `s[right]` 放進視窗。
- `while 視窗不合規定`：把 `s[left]` 移出視窗，`left += 1`。
- 這時視窗合規定，用 `right - left + 1` 更新答案。

裡面雖然有一個 `while`，但 `left` 從頭到尾只會往右走，最多走 n 步，所以整體還是 O(n)，不是 O(n²)。

### 看到什麼題目該想到它

| 題目裡出現 | 想到 |
|---|---|
| 「連續 k 個」「長度 k 的子陣列」「每 k 個的平均」 | 固定長度的視窗 |
| 「最長的子字串 / 子陣列，裡面不能……」 | 長度會變的視窗：不合規定就縮左邊 |
| 「最短的子陣列，和至少是……」 | 長度會變的視窗：合規定時一邊縮左邊、一邊更新答案 |
| 「子序列」（可以跳著選，不用連續） | **不是**滑動視窗，視窗只能處理連續的一段 |

### 用到的題目

| 題目 | 形狀 | 視窗裡記什麼 |
|---|---|---|
| [8.5 長度 k 的子陣列最大和](#85-長度-k-的子陣列最大和常考) | 固定長度 | 視窗的和 `window` |
| [8.6 最長不重複子字串](#86-最長不重複子字串常考) | 長度會變 | 視窗裡有哪些字元（set），或每個字元最後出現的位置（dict） |
| [6.10 最大連續子陣列和](06-arrays.md#610-最大連續子陣列和加分) | 對照：不是視窗 | 一樣是「連續的一段」，但長度不固定、也沒有「不合規定」的條件，所以用 Kadane：前面的和是負的就從自己重新開始 |

### 常見的坑

**坑：移出去的元素 index 算錯**

```python
nums = [1, 3, 2, 6, 4]
k = 3
window = sum(nums[:k])
sums = [window]
for right in range(k, len(nums)):
    window += nums[right] - nums[right - k - 1]
    sums.append(window)
print(sums)
```

<!-- output -->
```text
[6, 8, 11]
```
<!-- /output -->

正確的三個視窗和是 6、11、12。視窗是 `nums[right - k + 1]` 到 `nums[right]`，剛離開的是 `nums[right - k]`；多減 1 就扣錯了數字。第一次 `right - k - 1` 是 -1，Python 不會報錯，而是拿到最後一個元素，所以錯得很安靜。寫完用一個小例子把每個視窗的和印出來對一下。

### 一句話怎麼講

「我維護一個視窗，右邊加一個、左邊移一個，每個元素最多進出視窗各一次，所以是 O(n)，不用每一段都重新算。」

---

## 8.5 長度 k 的子陣列最大和【常考】

<!-- solution: ch08_05_max_sum_subarray -->

> 練習：[`practice/ch08_05_max_sum_subarray.py`](practice/ch08_05_max_sum_subarray.py) · 自我檢查：`python3 scripts/check.py ch08_05`

### 1. 題目

給一個整數 list `nums` 和整數 `k`，回傳「長度剛好是 k 的**連續**子陣列」裡最大的和。`k` 小於等於 0，或比 `nums` 的長度大時，回傳 `None`。

| 輸入 | 輸出 |
|---|---|
| `[2, 1, 5, 1, 3, 2]`，`k = 3` | `9`（5 + 1 + 3） |
| `[-3, -1, -2]`，`k = 2` | `-3`（-1 + -2） |
| `[1, 2]`，`k = 3` | `None` |
| `[]`，`k = 1` | `None` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 要的是**連續**的 k 個，不是隨便挑 k 個最大的。挑 k 個最大的是排序或 heap 的題目。
- 回傳的是**和**，不是那一段本身（要回傳那一段見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| `k` 比長度大、`k` 是 0 或負數怎麼辦？ | 根本沒有長度 k 的子陣列 | 回傳 `None` |
| 會有負數嗎？ | 全部是負數時，答案是負的，初始值不能用 0 | 會 |
| 可以用 `sum()` 嗎？ | 不行的話第一個視窗要自己用迴圈加 | 可以 |

</details>

### 3. 規律與做法

- **最直覺**：每個起點 `start` 都算一次 `sum(nums[start:start + k])`，共 n − k + 1 個視窗，每個要加 k 個數，O(n·k)。
- **滑動視窗**：相鄰的兩個視窗只差頭尾各一個數。視窗往右滑一格時，加上右邊新進來的 `nums[right]`、減掉左邊剛離開的 `nums[right - k]`，每次 O(1)。
- 先算第一個視窗 `sum(nums[:k])` 當作目前最好的答案，`right` 從 `k` 開始往右滑。
- 初始值用**第一個視窗的和**，不要用 0：全部是負數時，答案比 0 還小。

### 4. 程式

**最直覺：每個視窗重新加一次**

```python
def max_sum_brute(nums, k):
    if k <= 0 or k > len(nums):
        return None
    best = sum(nums[:k])
    for start in range(1, len(nums) - k + 1):
        best = max(best, sum(nums[start:start + k]))
    return best
```

**解法：滑動視窗**（面試的主解）

```python
def max_sum_window(nums, k):
    if k <= 0 or k > len(nums):
        return None
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best
```

```python
print(max_sum_brute([2, 1, 5, 1, 3, 2], 3), max_sum_window([2, 1, 5, 1, 3, 2], 3))
print(max_sum_window([-3, -1, -2], 2), max_sum_window([4], 1))
print(max_sum_window([1, 2], 3), max_sum_window([], 1), max_sum_window([1, 2], 0))
```

<!-- output -->
```text
9 9
-3 4
None None None
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個視窗重新加 | O(n·k) | O(1)（切片會暫時多 O(k)） |
| 滑動視窗 | O(n) | O(1) |

**一句話怎麼講**：「每次往右滑只加一個、減一個，每個數字進出視窗各一次，時間 O(n)；只記目前視窗的和跟最大值，空間 O(1)。重新加的寫法每個視窗要 O(k)，總共 O(n·k)。」

### 6. 常見錯誤

**錯誤 1：最大值的初始值用 0**

<details>
<summary>程式和執行結果</summary>

```python
def max_sum_zero_init(nums, k):
    if k <= 0 or k > len(nums):
        return None
    window = sum(nums[:k])
    best = 0
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best

print(max_sum_zero_init([-3, -1, -2], 2), max_sum_window([-3, -1, -2], 2))
```

<!-- output -->
```text
0 -3
```
<!-- /output -->

兩個視窗的和是 -4 和 -3，都比 0 小，`best` 一直停在 0，回傳了一個根本不存在的和。而且第一個視窗從來沒被拿來比過。初始值要用第一個視窗的和。

</details>

**錯誤 2：起點的範圍少了最後一個視窗**

<details>
<summary>程式和執行結果</summary>

```python
def max_sum_brute_short(nums, k):
    if k <= 0 or k > len(nums):
        return None
    best = sum(nums[:k])
    for start in range(1, len(nums) - k):
        best = max(best, sum(nums[start:start + k]))
    return best

print(max_sum_brute_short([1, 2, 9], 2), max_sum_brute([1, 2, 9], 2))
```

<!-- output -->
```text
3 11
```
<!-- /output -->

長度 n 的 list，長度 k 的視窗有 n − k + 1 個，最後一個的起點是 n − k。`range(1, n - k)` 不包含 n − k，最後一個視窗 `[2, 9]` 沒算到。

</details>

**錯誤 3：沒檢查 `k` 比長度大**

<details>
<summary>程式和執行結果</summary>

```python
def max_sum_no_check(nums, k):
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        best = max(best, window)
    return best

print(max_sum_no_check([1, 2], 3))
```

<!-- output -->
```text
3
```
<!-- /output -->

`nums[:3]` 在只有兩個元素時不會報錯，直接切到結尾；迴圈 `range(3, 2)` 是空的。結果安安靜靜地回傳 3，好像真的有一段長度 3 的子陣列。邊界要先擋掉。

</details>

### 7. 追問與變化題

**追問 1：要回傳是哪一段，不只是和？**

<details>
<summary>答案</summary>

多記一個 `best_start`，和變大時更新：

```python
def max_sum_window_where(nums, k):
    if k <= 0 or k > len(nums):
        return None
    window = sum(nums[:k])
    best, best_start = window, 0
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]
        if window > best:
            best, best_start = window, right - k + 1
    return nums[best_start:best_start + k]

print(max_sum_window_where([2, 1, 5, 1, 3, 2], 3))
```

<!-- output -->
```text
[5, 1, 3]
```
<!-- /output -->

用 `>` 而不是 `>=`：一樣大時留下比較前面的那一段。

</details>

**追問 2：改成「和至少是 `target` 的最短連續子陣列」有多長？**（LeetCode 209）

<details>
<summary>答案</summary>

長度不固定了，換成長度會變的視窗：`right` 一直加進來，和夠大的時候就記下長度，然後從左邊縮，看能不能更短。這個做法要求數字都是正的，縮左邊時和才一定會變小。

```python
def min_len_at_least(nums, target):
    left = 0
    total = 0
    best = None
    for right in range(len(nums)):
        total += nums[right]
        while total >= target:
            length = right - left + 1
            if best is None or length < best:
                best = length
            total -= nums[left]
            left += 1
    return best

print(min_len_at_least([2, 3, 1, 2, 4, 3], 7), min_len_at_least([1, 1, 1], 5))
```

<!-- output -->
```text
2 None
```
<!-- /output -->

`[4, 3]` 的和是 7，長度 2；`[1, 1, 1]` 全部加起來也不到 5，回傳 `None`。

</details>

---

## 8.6 最長不重複子字串【常考】

<!-- solution: ch08_06_longest_unique_substring -->

> 練習：[`practice/ch08_06_longest_unique_substring.py`](practice/ch08_06_longest_unique_substring.py) · 自我檢查：`python3 scripts/check.py ch08_06`

### 1. 題目

給一個字串 `s`，回傳「沒有重複字元的**連續**子字串」最長有多長。（LeetCode 3）

| 輸入 | 輸出 |
|---|---|
| `"abcabcbb"` | `3`（`"abc"`） |
| `"bbbbb"` | `1`（`"b"`） |
| `"pwwkew"` | `3`（`"wke"`；`"pwke"` 不連續，不算） |
| `""` | `0` |

### 2. 開口先確認

<details>
<summary>容易看錯的地方</summary>

- 要的是**子字串**（連續的一段），不是子序列。`"pwwkew"` 的 `"pwke"` 是跳著挑的，不算。
- 回傳的是**長度**，不是子字串本身（要回傳子字串見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 大小寫算不算同一個字元？ | 決定要不要先 `lower()` | 算不同字元（`"Aa"` 是 2） |
| 空白、標點也算字元嗎？ | 決定要不要先過濾 | 算 |
| 空字串回傳什麼？ | 迴圈一次都不會跑 | 0 |

</details>

### 3. 規律與做法

- **最直覺**：從每個起點往右延伸，用 set 記住看過的字元，遇到重複就停，記下這段的長度。每個起點最多往右走 n 步，O(n²)。
- **滑動視窗 + set**：視窗 `s[left:right + 1]` 裡的字元都不重複，set 記著視窗裡有哪些字元。`right` 每往右一格，如果 `s[right]` 已經在視窗裡，就從左邊一個一個移出（`remove(s[left])`、`left += 1`），**直到**它不在裡面為止，再把它加進來。這時視窗一定不重複，用 `right - left + 1` 更新答案。
- **滑動視窗 + dict**：不用一個一個移出，dict 記每個字元**最後一次出現的位置**。遇到重複的字元，`left` 直接跳到它上一次出現位置的下一格：`last[ch] + 1`。
- dict 版要寫 `left = max(left, last[ch] + 1)`：那個字元上一次出現的位置，可能已經在視窗左邊外面了，這時 `left` 不能往回跳（錯誤 2）。

### 4. 程式

**最直覺：每個起點往右延伸**

```python
def longest_unique_brute(s):
    best = 0
    for start in range(len(s)):
        seen = set()
        for ch in s[start:]:
            if ch in seen:
                break
            seen.add(ch)
        best = max(best, len(seen))
    return best
```

**解法一：滑動視窗 + set**（面試的主解）

```python
def longest_unique_set(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best
```

**解法二：滑動視窗 + dict，`left` 直接跳**

```python
def longest_unique_dict(s):
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last:
            left = max(left, last[ch] + 1)
        last[ch] = right
        best = max(best, right - left + 1)
    return best
```

```python
for s in ("abcabcbb", "bbbbb", "pwwkew", "", "abba"):
    print(repr(s), longest_unique_brute(s), longest_unique_set(s), longest_unique_dict(s))
```

<!-- output -->
```text
'abcabcbb' 3 3 3
'bbbbb' 1 1 1
'pwwkew' 3 3 3
'' 0 0 0
'abba' 2 2 2
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個起點往右延伸 | O(n²) | O(k)，k 是不同字元的個數 |
| 滑動視窗 + set | O(n)（每個字元進出 set 各一次） | O(k) |
| 滑動視窗 + dict | O(n)（只走一次） | O(k) |

**一句話怎麼講**：「`right` 走一次，`left` 也只會往右走，每個字元最多進出視窗各一次，所以時間 O(n)；set 或 dict 裡最多放所有不同的字元，空間 O(k)。」

### 6. 常見錯誤

**錯誤 1：set 版把 `while` 寫成 `if`**

<details>
<summary>程式和執行結果</summary>

```python
def longest_unique_if(s):
    seen = set()
    left = 0
    best = 0
    for right in range(len(s)):
        if s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        best = max(best, right - left + 1)
    return best

print(longest_unique_if("pwwkew"), longest_unique_set("pwwkew"))
```

<!-- output -->
```text
4 3
```
<!-- /output -->

第二個 `w` 進來時，只移出了最左邊的 `p`，前一個 `w` 還在視窗裡，視窗變成 `"ww"`，已經重複了卻還是拿來算長度，後面就一路算錯。重複的字元不一定在最左邊，要一直移到它不在視窗裡為止。

</details>

**錯誤 2：dict 版少了 `max`，`left` 往回跳**

<details>
<summary>程式和執行結果</summary>

```python
def longest_unique_no_max(s):
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

print(longest_unique_no_max("abba"), longest_unique_dict("abba"))
```

<!-- output -->
```text
3 2
```
<!-- /output -->

看到第二個 `b` 時，`left` 已經跳到 2；再看到第二個 `a`，它上一次出現在 0，`left` 被改回 1，視窗變成 `"bba"`，裡面明明有兩個 `b`，長度 3 卻被當成答案。`left` 只能往右，不能往回。

</details>

### 7. 追問與變化題

**追問 1：要回傳最長的那個子字串本身？**

<details>
<summary>答案</summary>

長度變大時，順便記下這段的起點：

```python
def longest_unique_substring(s):
    seen = set()
    left = 0
    best_start, best_len = 0, 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        if right - left + 1 > best_len:
            best_start, best_len = left, right - left + 1
    return s[best_start:best_start + best_len]

print(longest_unique_substring("abcabcbb"), longest_unique_substring("pwwkew"), repr(longest_unique_substring("")))
```

<!-- output -->
```text
abc wke ''
```
<!-- /output -->

</details>

**追問 2：改成「最多只能有 k 種不同字元」的最長子字串？**（LeetCode 340）

<details>
<summary>答案</summary>

一樣是長度會變的視窗，「不合規定」的條件換成「不同的字元超過 k 種」。視窗裡要知道每個字元有幾個，才知道移出一個之後那種字元還在不在，所以用 dict 計數（8.1）：

```python
def longest_k_distinct(s, k):
    counts = {}
    left = 0
    best = 0
    for right in range(len(s)):
        counts[s[right]] = counts.get(s[right], 0) + 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best

print(longest_k_distinct("eceba", 2), longest_k_distinct("aa", 1), longest_k_distinct("abc", 0))
```

<!-- output -->
```text
3 2 0
```
<!-- /output -->

`"eceba"` 最多兩種字元的最長一段是 `"ece"`，長度 3。次數減到 0 一定要 `del`，不然 `len(counts)` 會把已經不在視窗裡的字元也算進去。

</details>
