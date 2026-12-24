# 第 2 章 遞推與遞迴【必考】

| # | 題目 | 優先級 |
|---|---|---|
| 2.1 | [爬樓梯與費氏數列](#21-爬樓梯與費氏數列必考) | 【必考】 |
| 2.2 | [階乘](#22-階乘必考) | 【必考】 |
| 2.3 | [次方](#23-次方必考) | 【必考】 |
| 2.4 | [數字各位數加總](#24-數字各位數加總必考) | 【必考】 |
| 2.5 | [打家劫舍](#25-打家劫舍常考) | 【常考】 |
| 2.6 | [零錢兌換](#26-零錢兌換常考) | 【常考】 |
| 2.7 | [走格子](#27-走格子常考) | 【常考】 |
| 2.8 | [每階有成本，求最小成本](#28-爬樓梯變化每階有成本求最小成本加分) | 【加分】 |
| 2.9 | [最長遞增子序列](#29-最長遞增子序列加分) | 【加分】 |

---

## 2.1 爬樓梯與費氏數列【必考】

<!-- solution: ch02_01_climb_stairs -->

> 練習：[`practice/ch02_01_climb_stairs.py`](practice/ch02_01_climb_stairs.py) · 自我檢查：`python3 scripts/check.py ch02_01`

### 題目

1. **爬樓梯**：有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？
2. **費氏數列**：回傳第 n 個費氏數：F(0) = 0、F(1) = 1，之後每一項是前兩項的和。

| 爬樓梯 | 輸出 | 說明 |
|---|---|---|
| `n = 1` | `1` | 1 |
| `n = 2` | `2` | 1+1、2 |
| `n = 3` | `3` | 1+1+1、1+2、2+1 |
| `n = 5` | `8` | |

| 費氏數列 | 輸出 |
|---|---|
| `n = 0` | `0` |
| `n = 1` | `1` |
| `n = 6` | `8` |
| `n = 10` | `55` |

變化題：一次可以走 1、2、3 階。

<details>
<summary>解法</summary>

**爬樓梯，解法一：遞迴**（最直覺，照公式寫；O(2^n) 時間、O(n) 空間）

```python
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)
```

**爬樓梯，解法二：記憶化**（算過的存起來；O(n) 時間、O(n) 空間）

```python
def climb_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = climb_memo(n - 1, memo) + climb_memo(n - 2, memo)
    return memo[n]
```

**爬樓梯，解法三：迴圈存 list**（從小算到大；O(n) 時間、O(n) 空間）

```python
def climb_list(n):
    if n <= 2:
        return n
    ways = [0] * (n + 1)
    ways[1] = 1
    ways[2] = 2
    for i in range(3, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]
```

**爬樓梯，解法四：只用兩個變數**（面試的最終版；O(n) 時間、O(1) 空間）

```python
def climb_two_vars(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n + 1):
        a, b = b, a + b
    return b
```

```python
for n in range(1, 8):
    print(n, climb_recursive(n), climb_memo(n), climb_list(n), climb_two_vars(n))
```

<!-- output -->
```text
1 1 1 1 1
2 2 2 2 2
3 3 3 3 3
4 5 5 5 5
5 8 8 8 8
6 13 13 13 13
7 21 21 21 21
```
<!-- /output -->

**費氏數列，解法一：照定義寫遞迴**（O(2^n) 時間、O(n) 空間）

```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)
```

**費氏數列，解法二：迴圈，只留最後兩個數字**（O(n) 時間、O(1) 空間）

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

```python
for n in (0, 1, 6, 10):
    print(n, fib_recursive(n), fib_loop(n))
```

<!-- output -->
```text
0 0 0
1 1 1
6 8 8
10 55 55
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：一次可以走 1、2 或 3 階，遞迴**（O(3^n) 時間、O(n) 空間）

```python
def climb3_recursive(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return climb3_recursive(n - 1) + climb3_recursive(n - 2) + climb3_recursive(n - 3)
```

**變化題：一次可以走 1、2 或 3 階，迴圈**（O(n) 時間、O(n) 空間）

```python
def climb3_list(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            if i - step >= 0:
                ways[i] += ways[i - step]
    return ways[n]
```

```python
for n in range(1, 8):
    print(n, climb3_recursive(n), climb3_list(n))
```

<!-- output -->
```text
1 1 1
2 2 2
3 4 4
4 7 7
5 13 13
6 24 24
7 44 44
```
<!-- /output -->

</details>

---

## 2.2 階乘【必考】

<!-- solution: ch02_02_factorial -->

> 練習：[`practice/ch02_02_factorial.py`](practice/ch02_02_factorial.py) · 自我檢查：`python3 scripts/check.py ch02_02`

### 題目

回傳 n! = 1 × 2 × … × n，規定 0! = 1。

| 輸入 | 輸出 |
|---|---|
| `n = 4` | `24` |
| `n = 1` | `1` |
| `n = 0` | `1` |

<details>
<summary>解法</summary>

**寫法一：遞迴**（O(n) 時間、O(n) 空間）

```python
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)
```

**寫法二：迴圈**（O(n) 時間、O(1) 空間）

```python
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

</details>

---

## 2.3 次方【必考】

<!-- solution: ch02_03_power -->

> 練習：[`practice/ch02_03_power.py`](practice/ch02_03_power.py) · 自我檢查：`python3 scripts/check.py ch02_03`

### 題目

不用 `**` 和 `pow()`，回傳 `base` 的 `exp` 次方。

| 輸入 | 輸出 |
|---|---|
| `base = 2, exp = 10` | `1024` |
| `base = 3, exp = 0` | `1` |
| `base = -2, exp = 3` | `-8` |

<details>
<summary>解法</summary>

**用內建**（面試官沒禁止時）

```python
def power_builtin(base, exp):
    return base ** exp
```

**解法一：迴圈乘 exp 次**（O(exp) 時間、O(1) 空間）

```python
def power_loop(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result
```

**解法二：快速冪**（O(log exp) 時間、O(log exp) 空間）

```python
def power_fast(base, exp):
    if exp == 0:
        return 1
    half = power_fast(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base
```

```python
print(power_builtin(2, 10), power_loop(2, 10), power_fast(2, 10))
print(power_loop(-2, 3), power_fast(-2, 3), power_fast(3, 0))
```

<!-- output -->
```text
1024 1024 1024
-8 -8 1
```
<!-- /output -->

</details>

---

## 2.4 數字各位數加總【必考】

<!-- solution: ch02_04_digit_sum -->

> 練習：[`practice/ch02_04_digit_sum.py`](practice/ch02_04_digit_sum.py) · 自我檢查：`python3 scripts/check.py ch02_04`

### 題目

回傳整數 n 每一位數字的和，負數忽略負號。

| 輸入 | 輸出 |
|---|---|
| `n = 1234` | `10` |
| `n = 0` | `0` |
| `n = -507` | `12` |

<details>
<summary>解法</summary>

**用內建：轉成字串**（O(位數) 時間、O(位數) 空間）

```python
def digit_sum_str(n):
    return sum(int(d) for d in str(abs(n)))
```

**解法一：迴圈**（O(位數) 時間、O(1) 空間）

```python
def digit_sum_loop(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
```

**解法二：遞迴**（O(位數) 時間、O(位數) 空間）

```python
def digit_sum_recursive(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + digit_sum_recursive(n // 10)
```

```python
for n in (1234, 0, -507, 9):
    print(n, digit_sum_str(n), digit_sum_loop(n), digit_sum_recursive(n))
```

<!-- output -->
```text
1234 10 10 10
0 0 0 0
-507 12 12 12
9 9 9 9
```
<!-- /output -->

</details>

---

## 2.5 打家劫舍【常考】

<!-- solution: ch02_05_house_robber -->

> 練習：[`practice/ch02_05_house_robber.py`](practice/ch02_05_house_robber.py) · 自我檢查：`python3 scripts/check.py ch02_05`

### 題目

一排房子，`nums[i]` 是第 i 間裡的錢。相鄰的兩間不能都偷（會觸發警報），一個晚上最多能偷到多少錢？（LeetCode 198）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[1, 2, 3, 1]` | `4` | 偷第 0、2 間：1 + 3 |
| `[2, 7, 9, 3, 1]` | `12` | 偷第 0、2、4 間：2 + 9 + 1 |
| `[2, 1, 1, 2]` | `4` | 偷頭尾：2 + 2，中間連跳兩間 |
| `[]` | `0` | |

<details>
<summary>解法</summary>

**解法一：遞迴**（最直覺，照遞推式寫；O(2^n) 時間、O(n) 空間）

```python
def rob_recursive(nums):
    def best(k):
        if k == 0:
            return 0
        if k == 1:
            return nums[0]
        return max(best(k - 1), best(k - 2) + nums[k - 1])
    return best(len(nums))
```

**解法二：記憶化**（算過的存起來；O(n) 時間、O(n) 空間）

```python
def rob_memo(nums):
    memo = {}

    def best(k):
        if k == 0:
            return 0
        if k == 1:
            return nums[0]
        if k not in memo:
            memo[k] = max(best(k - 1), best(k - 2) + nums[k - 1])
        return memo[k]
    return best(len(nums))
```

**解法三：迴圈存 list**（從小算到大；O(n) 時間、O(n) 空間）

```python
def rob_list(nums):
    n = len(nums)
    if n == 0:
        return 0
    dp = [0] * (n + 1)
    dp[1] = nums[0]
    for k in range(2, n + 1):
        dp[k] = max(dp[k - 1], dp[k - 2] + nums[k - 1])
    return dp[n]
```

**解法四：只用兩個變數**（面試的最終版；O(n) 時間、O(1) 空間）

```python
def rob_two_vars(nums):
    a, b = 0, 0
    for x in nums:
        a, b = b, max(b, a + x)
    return b
```

```python
for nums in ([1, 2, 3, 1], [2, 7, 9, 3, 1], [2, 1, 1, 2], [5], []):
    print(nums, rob_recursive(nums), rob_memo(nums), rob_list(nums), rob_two_vars(nums))
```

<!-- output -->
```text
[1, 2, 3, 1] 4 4 4 4
[2, 7, 9, 3, 1] 12 12 12 12
[2, 1, 1, 2] 4 4 4 4
[5] 5 5 5 5
[] 0 0 0 0
```
<!-- /output -->

</details>

---

## 2.6 零錢兌換【常考】

<!-- solution: ch02_06_coin_change -->

> 練習：[`practice/ch02_06_coin_change.py`](practice/ch02_06_coin_change.py) · 自我檢查：`python3 scripts/check.py ch02_06`

### 題目

`coins` 是硬幣的面額，每種都有無限多個。湊出 `amount` 最少要幾個硬幣？湊不出來回傳 -1。（LeetCode 322）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `coins = [1, 2, 5], amount = 11` | `3` | 5 + 5 + 1 |
| `coins = [1, 3, 4], amount = 6` | `2` | 3 + 3 |
| `coins = [2], amount = 3` | `-1` | 湊不出來 |
| `coins = [1], amount = 0` | `0` | 不用任何硬幣 |

<details>
<summary>解法</summary>

**解法一：遞迴**（最直覺，會重複計算；指數 時間、O(amount) 空間）

```python
def coin_change_recursive(coins, amount):
    def fewest(a):
        if a == 0:
            return 0
        best = float("inf")
        for c in coins:
            if c <= a:
                best = min(best, fewest(a - c) + 1)
        return best
    answer = fewest(amount)
    return answer if answer != float("inf") else -1
```

**解法二：記憶化**（算過的存起來；O(amount × k) 時間、O(amount) 空間，k 是面額的種類數）

```python
def coin_change_memo(coins, amount):
    memo = {}

    def fewest(a):
        if a == 0:
            return 0
        if a not in memo:
            best = float("inf")
            for c in coins:
                if c <= a:
                    best = min(best, fewest(a - c) + 1)
            memo[a] = best
        return memo[a]
    answer = fewest(amount)
    return answer if answer != float("inf") else -1
```

**解法三：迴圈**（面試的主解；O(amount × k) 時間、O(amount) 空間）

```python
def coin_change(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1
```

```python
for coins, amount in (([1, 2, 5], 11), ([1, 3, 4], 6), ([2], 3), ([1], 0)):
    print(coins, amount, coin_change_recursive(coins, amount), coin_change_memo(coins, amount), coin_change(coins, amount))
print(coin_change([186, 419, 83, 408], 6249))
```

<!-- output -->
```text
[1, 2, 5] 11 3 3 3
[1, 3, 4] 6 2 2 2
[2] 3 -1 -1 -1
[1] 0 0 0 0
20
```
<!-- /output -->

</details>

---

## 2.7 走格子【常考】

<!-- solution: ch02_07_unique_paths -->

> 練習：[`practice/ch02_07_unique_paths.py`](practice/ch02_07_unique_paths.py) · 自我檢查：`python3 scripts/check.py ch02_07`

### 題目

m 列、n 欄的格子，從左上角走到右下角，每一步只能**往右**或**往下**，總共有幾種不同的走法？（LeetCode 62）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `m = 3, n = 7` | `28` | |
| `m = 3, n = 2` | `3` | 右下下、下右下、下下右 |
| `m = 3, n = 3` | `6` | |
| `m = 1, n = 1` | `1` | 起點就是終點 |

<details>
<summary>解法</summary>

**解法一：遞迴**（最直覺，照遞推式寫；指數 時間、O(m + n) 空間）

```python
def unique_paths_recursive(m, n):
    if m == 1 or n == 1:
        return 1
    return unique_paths_recursive(m - 1, n) + unique_paths_recursive(m, n - 1)
```

**解法二：記憶化**（算過的存起來；O(m × n) 時間、O(m × n) 空間）

```python
def unique_paths_memo(m, n, memo=None):
    if memo is None:
        memo = {}
    if m == 1 or n == 1:
        return 1
    if (m, n) not in memo:
        memo[(m, n)] = unique_paths_memo(m - 1, n, memo) + unique_paths_memo(m, n - 1, memo)
    return memo[(m, n)]
```

**解法三：二維表格**（從左上算到右下；O(m × n) 時間、O(m × n) 空間）

```python
def unique_paths_table(m, n):
    grid = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
    return grid[m - 1][n - 1]
```

**解法四：只留一列**（面試的最終版；O(m × n) 時間、O(n) 空間）

```python
def unique_paths_row(m, n):
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]
```

```python
for rows, cols in ((3, 7), (3, 2), (3, 3), (1, 1)):
    print(rows, cols, unique_paths_recursive(rows, cols), unique_paths_memo(rows, cols),
          unique_paths_table(rows, cols), unique_paths_row(rows, cols))
```

<!-- output -->
```text
3 7 28 28 28 28
3 2 3 3 3 3
3 3 6 6 6 6
1 1 1 1 1 1
```
<!-- /output -->

</details>

---

## 2.8 爬樓梯變化：每階有成本，求最小成本【加分】

<!-- solution: ch02_08_min_cost_stairs -->

> 練習：[`practice/ch02_08_min_cost_stairs.py`](practice/ch02_08_min_cost_stairs.py) · 自我檢查：`python3 scripts/check.py ch02_08`

### 題目

`cost[i]` 是踩上第 i 階要付的錢。可以從第 0 階或第 1 階開始，每次走 1 或 2 階，要走到**頂端**（最後一階再往上一步）。最少要付多少錢？（LeetCode 746）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `cost = [10, 15, 20]` | `15` | 從第 1 階開始，付 15，跨 2 階到頂端 |
| `cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]` | `6` | 避開所有 100 |

<details>
<summary>解法</summary>

**解法一：list**（O(n) 時間、O(n) 空間）

```python
def min_cost_list(cost):
    n = len(cost)
    best = [0] * (n + 1)
    for i in range(2, n + 1):
        best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])
    return best[n]
```

**解法二：只留最後兩個數字**（O(n) 時間、O(1) 空間）

```python
def min_cost_two_vars(cost):
    a, b = 0, 0
    for i in range(2, len(cost) + 1):
        a, b = b, min(b + cost[i - 1], a + cost[i - 2])
    return b
```

```python
print(min_cost_list([10, 15, 20]), min_cost_two_vars([10, 15, 20]))
print(min_cost_list([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]), min_cost_two_vars([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]))
```

<!-- output -->
```text
15 15
6 6
```
<!-- /output -->

</details>

---

## 2.9 最長遞增子序列【加分】

<!-- solution: ch02_09_longest_increasing_subsequence -->

> 練習：[`practice/ch02_09_longest_increasing_subsequence.py`](practice/ch02_09_longest_increasing_subsequence.py) · 自我檢查：`python3 scripts/check.py ch02_09`

### 題目

回傳 `nums` 裡最長的**嚴格遞增子序列**有多長。子序列可以跳著選，但要維持原本的先後順序。（LeetCode 300）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[10, 9, 2, 5, 3, 7, 101, 18]` | `4` | 例如 2, 3, 7, 18 |
| `[0, 1, 0, 3, 2, 3]` | `4` | 0, 1, 2, 3 |
| `[7, 7, 7, 7]` | `1` | 相等不算遞增 |
| `[]` | `0` | |

<details>
<summary>解法</summary>

**解法一：DP，O(n²)**（面試的主解；O(n) 空間）

```python
def lis_dp(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)
```

**解法二：二分搜尋，O(n log n)**（加分；O(n) 空間）

```python
from bisect import bisect_left

def lis_bisect(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
```

```python
for nums in ([10, 9, 2, 5, 3, 7, 101, 18], [0, 1, 0, 3, 2, 3], [7, 7, 7, 7], []):
    print(nums, lis_dp(nums), lis_bisect(nums))
```

<!-- output -->
```text
[10, 9, 2, 5, 3, 7, 101, 18] 4 4
[0, 1, 0, 3, 2, 3] 4 4
[7, 7, 7, 7] 1 1
[] 0 0
```
<!-- /output -->

</details>
