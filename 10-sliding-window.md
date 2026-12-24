# 第 10 章 滑動視窗【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 10.1 | [長度 k 的子陣列最大和](#101-長度-k-的子陣列最大和常考) | 【常考】 |
| 10.2 | [最長不重複子字串](#102-最長不重複子字串常考) | 【常考】 |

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

<details>
<summary>解法</summary>

**最直覺：每個視窗重新加一次**（O(n·k) 時間、O(1) 空間）

```python
def max_sum_brute(nums, k):
    if k <= 0 or k > len(nums):
        return None
    best = sum(nums[:k])
    for start in range(1, len(nums) - k + 1):
        best = max(best, sum(nums[start:start + k]))
    return best
```

**解法：滑動視窗**（面試的主解；O(n) 時間、O(1) 空間）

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

<details>
<summary>解法</summary>

**最直覺：每個起點往右延伸**（O(n²) 時間、O(k) 空間，k 是不同字元的個數）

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

**解法一：滑動視窗 + set**（面試的主解；O(n) 時間、O(k) 空間）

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

**解法二：滑動視窗 + dict，`left` 直接跳**（O(n) 時間、O(k) 空間）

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

</details>
