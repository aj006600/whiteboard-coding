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
<summary>思路</summary>

- **規律**：相鄰的兩個視窗只差頭尾各一個數。先算第一個視窗 `sum(nums[:k])`，之後每往右滑一格，加上新進來的 `nums[right]`、減掉剛離開的 `nums[right - k]`，每次 O(1)。
- **初始值**：最大值用第一個視窗的和，不要用 0；全部是負數時，答案比 0 還小。
- **最常見的錯**：減掉的 index 算錯，剛離開的是 `nums[right - k]`；沒先擋掉 `k` 比長度大，`nums[:k]` 不會報錯，會默默回傳一個不存在的和。

</details>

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

print(max_sum_brute([2, 1, 5, 1, 3, 2], 3), max_sum_brute([-3, -1, -2], 2), max_sum_brute([1, 2], 3))
```

<!-- output -->
```text
9 -3 None
```
<!-- /output -->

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

print(max_sum_window([2, 1, 5, 1, 3, 2], 3), max_sum_window([-3, -1, -2], 2), max_sum_window([1, 2], 3))
```

<!-- output -->
```text
9 -3 None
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
<summary>思路</summary>

- **規律**：視窗 `s[left:right + 1]` 裡的字元都不重複，set 記著視窗裡有哪些字元。`right` 每往右一格，如果 `s[right]` 已經在視窗裡，就從左邊一個一個移出，直到它不在裡面，再把它加進來，用 `right - left + 1` 更新答案。
- **為什麼是 O(n)**：雖然裡面有一個 `while`，但 `left` 只會往右走，每個字元最多進出視窗各一次。
- **更快一點**：dict 記每個字元最後出現的位置，遇到重複就讓 `left` 直接跳到 `last[ch] + 1`；要寫 `left = max(left, last[ch] + 1)`，`left` 不能往回跳。
- **最常見的錯**：`while` 寫成 `if`，只移出一個字元，重複的那個可能還在視窗裡，`"pwwkew"` 會算出 4，正確是 3。

</details>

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

print([longest_unique_brute(s) for s in ("abcabcbb", "bbbbb", "pwwkew", "")])
```

<!-- output -->
```text
[3, 1, 3, 0]
```
<!-- /output -->

**解法：滑動視窗 + set**（面試的主解；O(n) 時間、O(k) 空間）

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

print([longest_unique_set(s) for s in ("abcabcbb", "bbbbb", "pwwkew", "")])
```

<!-- output -->
```text
[3, 1, 3, 0]
```
<!-- /output -->

</details>
