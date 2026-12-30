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
<summary>思路</summary>

- **規律**：想最後一步。站上第 n 階之前，一定在第 n − 1 階（跨 1）或第 n − 2 階（跨 2），所以 f(n) = f(n − 1) + f(n − 2)，f(1) = 1、f(2) = 2。費氏是同一個遞推式，只是從 F(0) = 0、F(1) = 1 開始，爬樓梯的 f(n) 就是 F(n + 1)。
- **為什麼要改成迴圈**：純遞迴會重複算同一個 f(k)，呼叫次數指數成長（n = 25 就要 15 萬次）；從小算到大只需要前兩項，用兩個變數就是 O(n) 時間、O(1) 空間。
- **記憶化**：不想改成迴圈的話，把算過的存進 dict，或在函式上加 `@functools.cache`，一樣是 O(n)。
- **變化題**：一次可以走 1、2、3 階，就是每一階把「可以跨上來的那幾階」加起來；`ways[0] = 1`，記得檢查 `i - step >= 0`。
- **最常見的錯**：`a = b`、`b = a + b` 分兩行寫，第二行用到的是新的 `a`；要寫成 `a, b = b, a + b` 同時更新。

</details>

<details>
<summary>解法</summary>

**爬樓梯，解法一：遞迴**（最直覺，照公式寫；O(2^n) 時間、O(n) 空間）

```python
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)

print([climb_recursive(n) for n in range(1, 8)])
```

<!-- output -->
```text
[1, 2, 3, 5, 8, 13, 21]
```
<!-- /output -->

**爬樓梯，解法二：只用兩個變數**（面試的最終版；O(n) 時間、O(1) 空間）

```python
def climb_two_vars(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n + 1):
        a, b = b, a + b
    return b

print([climb_two_vars(n) for n in range(1, 8)], climb_two_vars(45))
```

<!-- output -->
```text
[1, 2, 3, 5, 8, 13, 21] 1836311903
```
<!-- /output -->

**費氏數列，解法一：照定義寫遞迴**（O(2^n) 時間、O(n) 空間）

```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

print([fib_recursive(n) for n in range(11)])
```

<!-- output -->
```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
```
<!-- /output -->

**費氏數列，解法二：迴圈，只留最後兩個數字**（O(n) 時間、O(1) 空間）

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print([fib_loop(n) for n in range(11)], fib_loop(50))
```

<!-- output -->
```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55] 12586269025
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：一次可以走 1、2 或 3 階**（O(n) 時間、O(n) 空間）

```python
def climb3_list(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            if i - step >= 0:
                ways[i] += ways[i - step]
    return ways[n]

print([climb3_list(n) for n in range(1, 8)])
```

<!-- output -->
```text
[1, 2, 4, 7, 13, 24, 44]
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
<summary>思路</summary>

- **規律**：n! = n × (n − 1)!，終止條件是 n <= 1 時回傳 1（0! 也是 1）。迴圈版從 `result = 1` 開始，乘到 n。
- **跟爬樓梯不同**：每一層只呼叫自己一次，是一條直線，不會重複計算，遞迴和迴圈都是 O(n)；差在遞迴要 O(n) 的呼叫堆疊。
- **最常見的錯**：`result` 從 0 開始（乘法的起點是 1）；`range(1, n)` 少乘了 n。

</details>

<details>
<summary>解法</summary>

**解法一：遞迴**（O(n) 時間、O(n) 空間）

```python
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

print(factorial_recursive(4), factorial_recursive(1), factorial_recursive(0))
```

<!-- output -->
```text
24 1 1
```
<!-- /output -->

**解法二：迴圈**（O(n) 時間、O(1) 空間）

```python
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial_loop(4), factorial_loop(1), factorial_loop(0))
```

<!-- output -->
```text
24 1 1
```
<!-- /output -->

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
<summary>思路</summary>

- **規律**：迴圈從 `result = 1` 開始，乘 `exp` 次 `base`，O(exp)。
- **快速冪**：先算一半 `half = power(base, exp // 2)`，偶數回傳 `half * half`，奇數再多乘一個 `base`；每次砍一半，O(log exp)。
- **用內建**：`base ** exp` 或 `pow(base, exp)`，通常會被要求不准用。
- **最常見的錯**：一半算了兩次（兩次呼叫再相乘），又退回 O(exp)；用 `/` 而不是 `//`，次方變成小數，遞迴停不下來。

</details>

<details>
<summary>解法</summary>

**解法一：迴圈乘 exp 次**（O(exp) 時間、O(1) 空間）

```python
def power_loop(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result

print(power_loop(2, 10), power_loop(3, 0), power_loop(-2, 3))
```

<!-- output -->
```text
1024 1 -8
```
<!-- /output -->

**解法二：快速冪**（O(log exp) 時間、O(log exp) 空間）

```python
def power_fast(base, exp):
    if exp == 0:
        return 1
    half = power_fast(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base

print(power_fast(2, 10), power_fast(3, 0), power_fast(-2, 3))
```

<!-- output -->
```text
1024 1 -8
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
<summary>思路</summary>

- **規律**：`n % 10` 拿個位數、`n // 10` 去掉個位數，重複到 n 變成 0；負數先 `abs()`。遞迴版：各位數和 = 個位數 + 去掉個位數之後的各位數和，只剩一位數時就是它自己。
- **用內建**：轉成字串，`sum(int(d) for d in str(abs(n)))`。
- **最常見的錯**：負數沒有先取絕對值。`-1 // 10` 是 `-1`，永遠不會變成 0，`while n != 0` 會變成無窮迴圈。

</details>

<details>
<summary>解法</summary>

**解法一：迴圈**（O(位數) 時間、O(1) 空間）

```python
def digit_sum_loop(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

print(digit_sum_loop(1234), digit_sum_loop(0), digit_sum_loop(-507))
```

<!-- output -->
```text
10 0 12
```
<!-- /output -->

**解法二：遞迴**（O(位數) 時間、O(位數) 空間）

```python
def digit_sum_recursive(n):
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + digit_sum_recursive(n // 10)

print(digit_sum_recursive(1234), digit_sum_recursive(0), digit_sum_recursive(-507))
```

<!-- output -->
```text
10 0 12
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
<summary>思路</summary>

- **規律**：想最後一間偷不偷。不偷，就是前 k − 1 間的最好結果；偷，前一間就不能偷，是前 k − 2 間的最好結果加上這一間：best(k) = max(best(k − 1), best(k − 2) + nums[k − 1])。
- **跟爬樓梯一樣**：只用到前兩項，可以從遞迴一路改到兩個變數；差別是爬樓梯把兩種來源加起來，這題取比較大的。
- **最常見的錯**：以為是隔一間偷一間。`[2, 1, 1, 2]` 最好的是偷頭尾 2 + 2 = 4，中間連跳兩間。

</details>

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

print(rob_recursive([1, 2, 3, 1]), rob_recursive([2, 7, 9, 3, 1]), rob_recursive([2, 1, 1, 2]))
```

<!-- output -->
```text
4 12 4
```
<!-- /output -->

**解法二：只用兩個變數**（面試的最終版；O(n) 時間、O(1) 空間）

```python
def rob_two_vars(nums):
    a, b = 0, 0
    for x in nums:
        a, b = b, max(b, a + x)
    return b

print(rob_two_vars([1, 2, 3, 1]), rob_two_vars([2, 7, 9, 3, 1]), rob_two_vars([2, 1, 1, 2]), rob_two_vars([]))
```

<!-- output -->
```text
4 12 4 0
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
<summary>思路</summary>

- **規律**：湊出 a 的最後一枚硬幣一定是某個面額 c，所以 fewest(a) = 1 + min(fewest(a − c))，fewest(0) = 0。迴圈版 `dp[a]` 從 1 算到 amount，用到的 `dp[a - c]` 都已經算好了。
- **湊不出來**：`dp` 先設成 `float("inf")`，`min` 時會被真正的答案取代；最後還是 `inf` 就回傳 -1。
- **最常見的錯**：先拿最大的面額（貪心）。`[1, 3, 4]` 湊 6，先拿 4 要 3 枚，其實 3 + 3 只要 2 枚。dp 的初始值用 0 也會錯，`min` 永遠停在 0。

</details>

<details>
<summary>解法</summary>

**解法一：遞迴**（最直覺，會重複計算；指數時間、O(amount) 空間）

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

print(coin_change_recursive([1, 2, 5], 11), coin_change_recursive([1, 3, 4], 6), coin_change_recursive([2], 3))
```

<!-- output -->
```text
3 2 -1
```
<!-- /output -->

**解法二：迴圈**（面試的主解；O(amount × k) 時間、O(amount) 空間，k 是面額的種類數）

```python
def coin_change(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1

print(coin_change([1, 2, 5], 11), coin_change([1, 3, 4], 6), coin_change([2], 3))
```

<!-- output -->
```text
3 2 -1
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
<summary>思路</summary>

- **規律**：走到右下角的最後一步，只可能從上面或左邊過來，所以每一格 = 上面一格 + 左邊一格；第一列和第一欄都只有 1 種走法。
- **表格**：先開一張全是 1 的表，從 `grid[1][1]` 開始填，答案在 `grid[m - 1][n - 1]`。算下一列只需要上一列，所以也可以只留一列，空間降到 O(n)。
- **最常見的錯**：遞迴的終止條件只寫 `m == 1`，n 那一支會一直減下去停不下來；`m == 1 or n == 1` 都要回傳 1。

</details>

<details>
<summary>解法</summary>

**解法一：遞迴**（最直覺，照遞推式寫；指數時間、O(m + n) 空間）

```python
def unique_paths_recursive(m, n):
    if m == 1 or n == 1:
        return 1
    return unique_paths_recursive(m - 1, n) + unique_paths_recursive(m, n - 1)

print(unique_paths_recursive(3, 7), unique_paths_recursive(3, 2), unique_paths_recursive(1, 1))
```

<!-- output -->
```text
28 3 1
```
<!-- /output -->

**解法二：二維表格**（從左上算到右下；O(m × n) 時間、O(m × n) 空間）

```python
def unique_paths_table(m, n):
    grid = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
    return grid[m - 1][n - 1]

print(unique_paths_table(3, 7), unique_paths_table(3, 2), unique_paths_table(1, 1))
```

<!-- output -->
```text
28 3 1
```
<!-- /output -->

</details>
