# 第 10 章 滑動視窗【常考】

> **一句話重點**：看到「連續的一段、長度 k、最長或最短的子陣列、子字串」想**滑動視窗**：用 `left`、`right` 夾住連續的一段，右邊加進來、左邊移出去，只處理進出的那兩個元素。每個元素最多進出視窗各一次，所以把每一段都重新算的 O(n·k) 或 O(n²) 降到 O(n)。長度固定就加新減舊（10.1）；長度會變就讓 `right` 一直擴張，不合規定時縮左邊（10.2）。子序列（可以跳著選）不是滑動視窗。dict 計數、set、雙指標這些手法整理在[小抄第 3 節](cheatsheet.md#3-常用手法與適用題型)。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 10.1 | [長度 k 的子陣列最大和](#101-長度-k-的子陣列最大和常考) | 【常考】 | 先算第一個視窗，之後每次加上新進來的、減掉剛離開的；初始值用第一個視窗，不用 0 |
| 10.2 | [最長不重複子字串](#102-最長不重複子字串常考) | 【常考】 | 右邊一直擴張，遇到重複就從左邊移出到不重複；dict 版 `left = max(left, last[ch] + 1)` |

---

## 10.1 長度 k 的子陣列最大和【常考】

<!-- solution: ch10_01_max_sum_subarray -->

> 練習：[`practice/ch10_01_max_sum_subarray.py`](practice/ch10_01_max_sum_subarray.py) · 自我檢查：`python3 scripts/check.py ch10_01`

### 題目

給一個整數 list `nums` 和整數 `k`，回傳「長度剛好是 k 的**連續**子陣列」裡最大的和。`k` 小於等於 0，或比 `nums` 的長度大時，回傳 `None`。

| 輸入 | 輸出 |
|---|---|
| `[2, 1, 5, 1, 3, 2]`，`k = 3` | `9`（5 + 1 + 3） |
| `[-3, -1, -2]`，`k = 2` | `-3`（-1 + -2） |
| `[1, 2]`，`k = 3` | `None` |
| `[]`，`k = 1` | `None` |

### 解法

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

<details>
<summary>規律與做法</summary>

- **最直覺**：每個起點 `start` 都算一次 `sum(nums[start:start + k])`，共 n − k + 1 個視窗，每個要加 k 個數，O(n·k)。
- **滑動視窗**：相鄰的兩個視窗只差頭尾各一個數。視窗往右滑一格時，加上右邊新進來的 `nums[right]`、減掉左邊剛離開的 `nums[right - k]`，每次 O(1)。
- 先算第一個視窗 `sum(nums[:k])` 當作目前最好的答案，`right` 從 `k` 開始往右滑。
- 初始值用**第一個視窗的和**，不要用 0：全部是負數時，答案比 0 還小。
- 滑動視窗是同向雙指標的一種：`left`、`right` 都只往右走，兩個指標中間夾的這一段就是答案要看的東西。這題視窗長度固定是 k，所以右邊加進一個，左邊就移出一個。
- 對照 [5.9 最大連續子陣列和](05-arrays.md#59-最大連續子陣列和加分)：一樣是「連續的一段」，但長度不固定，也沒有「不合規定」的條件，所以不用視窗，用 Kadane：前面的和是負的，就從自己重新開始。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個視窗重新加 | O(n·k) | O(1)（切片會暫時多 O(k)） |
| 滑動視窗 | O(n) | O(1) |

**一句話怎麼講**：「每次往右滑只加一個、減一個，每個數字進出視窗各一次，時間 O(n)；只記目前視窗的和跟最大值，空間 O(1)。重新加的寫法每個視窗要 O(k)，總共 O(n·k)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：最大值的初始值用 0**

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

**錯誤 2：起點的範圍少了最後一個視窗**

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

**錯誤 3：沒檢查 `k` 比長度大**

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

**錯誤 4：移出去的元素 index 算錯**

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：要回傳是哪一段，不只是和？**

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

**追問 2：改成「和至少是 `target` 的最短連續子陣列」有多長？**（LeetCode 209）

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

## 10.2 最長不重複子字串【常考】

<!-- solution: ch10_02_longest_unique_substring -->

> 練習：[`practice/ch10_02_longest_unique_substring.py`](practice/ch10_02_longest_unique_substring.py) · 自我檢查：`python3 scripts/check.py ch10_02`

### 題目

給一個字串 `s`，回傳「沒有重複字元的**連續**子字串」最長有多長。（LeetCode 3）

| 輸入 | 輸出 |
|---|---|
| `"abcabcbb"` | `3`（`"abc"`） |
| `"bbbbb"` | `1`（`"b"`） |
| `"pwwkew"` | `3`（`"wke"`；`"pwke"` 不連續，不算） |
| `""` | `0` |

### 解法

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

<details>
<summary>規律與做法</summary>

- **最直覺**：從每個起點往右延伸，用 set 記住看過的字元，遇到重複就停，記下這段的長度。每個起點最多往右走 n 步，O(n²)。
- **滑動視窗 + set**：視窗 `s[left:right + 1]` 裡的字元都不重複，set 記著視窗裡有哪些字元。`right` 每往右一格，如果 `s[right]` 已經在視窗裡，就從左邊一個一個移出（`remove(s[left])`、`left += 1`），**直到**它不在裡面為止，再把它加進來。這時視窗一定不重複，用 `right - left + 1` 更新答案。
- **滑動視窗 + dict**：不用一個一個移出，dict 記每個字元**最後一次出現的位置**。遇到重複的字元，`left` 直接跳到它上一次出現位置的下一格：`last[ch] + 1`。
- dict 版要寫 `left = max(left, last[ch] + 1)`：那個字元上一次出現的位置，可能已經在視窗左邊外面了，這時 `left` 不能往回跳（錯誤 2）。

**長度會變的視窗，骨架都長這樣**（這題、10.1 的追問 2、這題的追問 2 都是）：

- `for right in range(len(s))`：把 `s[right]` 放進視窗。
- `while 視窗不合規定`：把 `s[left]` 移出視窗，`left += 1`。
- 這時視窗合規定，用 `right - left + 1` 更新答案。

裡面雖然有一個 `while`，但 `left` 從頭到尾只會往右走，最多走 n 步，所以整體還是 O(n)，不是 O(n²)。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 每個起點往右延伸 | O(n²) | O(k)，k 是不同字元的個數 |
| 滑動視窗 + set | O(n)（每個字元進出 set 各一次） | O(k) |
| 滑動視窗 + dict | O(n)（只走一次） | O(k) |

**一句話怎麼講**：「`right` 走一次，`left` 也只會往右走，每個字元最多進出視窗各一次，所以時間 O(n)；set 或 dict 裡最多放所有不同的字元，空間 O(k)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：set 版把 `while` 寫成 `if`**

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

**錯誤 2：dict 版少了 `max`，`left` 往回跳**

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

<details>
<summary>追問與變化題</summary>

**追問 1：要回傳最長的那個子字串本身？**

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

**追問 2：改成「最多只能有 k 種不同字元」的最長子字串？**（LeetCode 340）

一樣是長度會變的視窗，「不合規定」的條件換成「不同的字元超過 k 種」。視窗裡要知道每個字元有幾個，才知道移出一個之後那種字元還在不在，所以用 dict 計數（同 [4.3](04-strings.md#43-統計每個字元出現次數常考)）：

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
