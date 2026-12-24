# 第 3 章 數字題【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 3.1 | [FizzBuzz](#31-fizzbuzz常考) | 【常考】 |
| 3.2 | [判斷質數](#32-判斷質數常考) | 【常考】 |
| 3.3 | [列出 n 以內的質數](#33-列出-n-以內的質數常考) | 【常考】 |
| 3.4 | [最大公因數與最小公倍數](#34-最大公因數與最小公倍數常考) | 【常考】 |
| 3.5 | [反轉整數與回文數](#35-反轉整數與回文數常考) | 【常考】 |
| 3.6 | [1 到 n 的總和與奇偶數和](#36-1-到-n-的總和與奇偶數和常考) | 【常考】 |

---

## 3.1 FizzBuzz【常考】

<!-- solution: ch03_01_fizzbuzz -->

> 練習：[`practice/ch03_01_fizzbuzz.py`](practice/ch03_01_fizzbuzz.py) · 自我檢查：`python3 scripts/check.py ch03_01`

### 題目

回傳 1 到 n 的字串 list：3 的倍數換成 `"Fizz"`，5 的倍數換成 `"Buzz"`，同時是 3 和 5 的倍數換成 `"FizzBuzz"`，其他的放數字本身（轉成字串）。

| 輸入 | 輸出 |
|---|---|
| `n = 5` | `["1", "2", "Fizz", "4", "Buzz"]` |
| `n = 15` | 前 14 個之後，最後一個是 `"FizzBuzz"` |
| `n = 0` | `[]` |

變化題：判斷閏年。能被 4 整除是閏年，但能被 100 整除的不是，能被 400 整除的又是。

<details>
<summary>解法</summary>

**解法一：if / elif，15 的倍數最先判斷**（O(n) 時間、O(n) 空間）

```python
def fizzbuzz_if(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result
```

**解法二：把字串接起來**（O(n) 時間、O(n) 空間）

```python
def fizzbuzz_concat(n):
    result = []
    for i in range(1, n + 1):
        word = ""
        if i % 3 == 0:
            word += "Fizz"
        if i % 5 == 0:
            word += "Buzz"
        if word == "":
            word = str(i)
        result.append(word)
    return result
```

```python
print(fizzbuzz_if(15))
print(fizzbuzz_concat(15) == fizzbuzz_if(15), fizzbuzz_if(0))
```

<!-- output -->
```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
True []
```
<!-- /output -->

```python
for word in fizzbuzz_if(5):
    print(word)
```

<!-- output -->
```text
1
2
Fizz
4
Buzz
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：判斷閏年**（O(1) 時間、O(1) 空間）

```python
def is_leap_bool(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

for year in [2024, 2023, 1900, 2000, 2100]:
    print(year, is_leap_bool(year))
```

<!-- output -->
```text
2024 True
2023 False
1900 False
2000 True
2100 False
```
<!-- /output -->

</details>

---

## 3.2 判斷質數【常考】

<!-- solution: ch03_02_is_prime -->

> 練習：[`practice/ch03_02_is_prime.py`](practice/ch03_02_is_prime.py) · 自我檢查：`python3 scripts/check.py ch03_02`

### 題目

判斷整數 n 是不是質數：大於 1，而且只能被 1 和自己整除。

| 輸入 | 輸出 |
|---|---|
| `n = 7` | `True` |
| `n = 9` | `False` |
| `n = 2` | `True` |
| `n = 1` | `False` |

<details>
<summary>解法</summary>

**解法一：從 2 試到 n - 1**（O(n) 時間、O(1) 空間）

```python
def is_prime_basic(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
```

**解法二：只試到根號 n**（O(√n) 時間、O(1) 空間）

```python
def is_prime_sqrt(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
```

```python
print([k for k in range(-2, 30) if is_prime_sqrt(k)])
print(is_prime_basic(97), is_prime_sqrt(97), is_prime_sqrt(91))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
True True False
```
<!-- /output -->

</details>

---

## 3.3 列出 n 以內的質數【常考】

<!-- solution: ch03_03_primes_up_to -->

> 練習：[`practice/ch03_03_primes_up_to.py`](practice/ch03_03_primes_up_to.py) · 自我檢查：`python3 scripts/check.py ch03_03`

### 題目

回傳 2 到 n（含 n）之間所有的質數，由小到大。

| 輸入 | 輸出 |
|---|---|
| `n = 10` | `[2, 3, 5, 7]` |
| `n = 2` | `[2]` |
| `n = 1` | `[]` |

<details>
<summary>解法</summary>

**解法一：每個數字都判斷一次**（`is_prime` 同 3.2 解法二；O(n√n) 時間、O(1) 空間）

```python
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primes_basic(n):
    result = []
    for k in range(2, n + 1):
        if is_prime(k):
            result.append(k)
    return result
```

**解法二：篩法**（O(n log log n) 時間、O(n) 空間）

```python
def primes_sieve(n):
    prime = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return result
```

```python
print(primes_basic(30))
print(primes_sieve(30))
print(primes_sieve(2), primes_sieve(1), len(primes_sieve(1000)))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
[2] [] 168
```
<!-- /output -->

</details>

---

## 3.4 最大公因數與最小公倍數【常考】

<!-- solution: ch03_04_gcd_lcm -->

> 練習：[`practice/ch03_04_gcd_lcm.py`](practice/ch03_04_gcd_lcm.py) · 自我檢查：`python3 scripts/check.py ch03_04`

### 題目

- `gcd(a, b)`：同時整除 a 和 b 的最大整數（Greatest Common Divisor）。
- `lcm(a, b)`：同時是 a 和 b 倍數的最小正整數（Least Common Multiple）；有一個是 0 時回傳 0。

| 輸入 | 輸出 |
|---|---|
| `gcd(12, 18)` | `6` |
| `gcd(7, 5)` | `1` |
| `gcd(0, 5)` | `5` |
| `lcm(4, 6)` | `12` |

<details>
<summary>解法</summary>

**用內建**

```python
import math


def gcd_builtin(a, b):
    return math.gcd(a, b)
```

**解法一：從比較小的數往下試**（O(min(a, b)) 時間、O(1) 空間）

```python
def gcd_loop(a, b):
    for d in range(min(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return d
    return max(a, b)
```

**解法二：輾轉相除法**（O(log min(a, b)) 時間、O(1) 空間）

```python
def gcd_euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

**最小公倍數**（O(log min(a, b)) 時間、O(1) 空間）

```python
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return a // gcd_euclid(a, b) * b
```

```python
for a, b in [(12, 18), (7, 5), (0, 5), (48, 180)]:
    print(a, b, gcd_builtin(a, b), gcd_loop(a, b), gcd_euclid(a, b), lcm(a, b))
```

<!-- output -->
```text
12 18 6 6 6 36
7 5 1 1 1 35
0 5 5 5 5 0
48 180 12 12 12 720
```
<!-- /output -->

</details>

---

## 3.5 反轉整數與回文數【常考】

<!-- solution: ch03_05_reverse_integer -->

> 練習：[`practice/ch03_05_reverse_integer.py`](practice/ch03_05_reverse_integer.py) · 自我檢查：`python3 scripts/check.py ch03_05`

### 題目

1. **反轉整數**：把整數的位數倒過來，負數保留負號，反轉後開頭的 0 會消失。
2. **判斷回文數**：判斷整數 x 正著讀和倒著讀是不是一樣。負數不是回文（`"-121"` 倒過來是 `"121-"`）。

| 反轉整數 | 輸出 |
|---|---|
| `123` | `321` |
| `-123` | `-321` |
| `120` | `21` |
| `0` | `0` |

| 回文數 | 輸出 |
|---|---|
| `121` | `True` |
| `123` | `False` |
| `-121` | `False` |
| `10` | `False` |
| `0` | `True` |

<details>
<summary>解法</summary>

**反轉整數，用內建：轉成字串再反轉**（O(位數) 時間、O(位數) 空間）

```python
def reverse_int_str(x):
    sign = -1 if x < 0 else 1
    return sign * int(str(abs(x))[::-1])
```

**反轉整數，不用內建：用 % 10 一位一位拿出來**（O(位數) 時間、O(1) 空間）

```python
def reverse_int_math(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x > 0:
        result = result * 10 + x % 10
        x //= 10
    return sign * result
```

```python
for x in [123, -123, 120, 0, 1000]:
    print(x, reverse_int_str(x), reverse_int_math(x))
```

<!-- output -->
```text
123 321 321
-123 -321 -321
120 21 21
0 0 0
1000 1 1
```
<!-- /output -->

**回文數，用內建：轉成字串比較**（O(位數) 時間、O(位數) 空間）

```python
def is_palindrome_num_str(x):
    if x < 0:
        return False
    s = str(x)
    return s == s[::-1]
```

**回文數，不用內建：反轉整個數字再比較**（O(位數) 時間、O(1) 空間）

```python
def is_palindrome_num_math(x):
    if x < 0:
        return False
    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    return reversed_num == original
```

```python
for x in [121, 123, -121, 10, 0, 1221]:
    print(x, is_palindrome_num_str(x), is_palindrome_num_math(x))
```

<!-- output -->
```text
121 True True
123 False False
-121 False False
10 False False
0 True True
1221 True True
```
<!-- /output -->

</details>

---

## 3.6 1 到 n 的總和與奇偶數和【常考】

<!-- solution: ch03_06_sum_odd_even -->

> 練習：[`practice/ch03_06_sum_odd_even.py`](practice/ch03_06_sum_odd_even.py) · 自我檢查：`python3 scripts/check.py ch03_06`

### 題目

1. 回傳 1 + 2 + … + n。
2. 回傳 `(1 到 n 的奇數和, 1 到 n 的偶數和)`。

| 輸入 | 總和 | 奇偶數和 |
|---|---|---|
| `n = 10` | `55` | `(25, 30)` |
| `n = 5` | `15` | `(9, 6)` |
| `n = 0` | `0` | `(0, 0)` |

<details>
<summary>解法</summary>

**總和，解法一：迴圈**（O(n) 時間、O(1) 空間）

```python
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
```

**總和，解法二：遞迴**（O(n) 時間、O(n) 空間）

```python
def sum_recursive(n):
    if n == 0:
        return 0
    return n + sum_recursive(n - 1)
```

**總和，解法三：公式**（O(1) 時間、O(1) 空間）

```python
def sum_formula(n):
    return n * (n + 1) // 2
```

**奇偶數和，解法一：迴圈**（O(n) 時間、O(1) 空間）

```python
def odd_even_sums_loop(n):
    odd_sum = 0
    even_sum = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            odd_sum += i
        else:
            even_sum += i
    return odd_sum, even_sum
```

**奇偶數和，解法二：公式**（O(1) 時間、O(1) 空間）

```python
def odd_even_sums_formula(n):
    odd_count = (n + 1) // 2
    even_count = n // 2
    return odd_count * odd_count, even_count * (even_count + 1)
```

```python
for n in [10, 5, 1, 0, 100]:
    print(n, sum_loop(n), sum_recursive(n), sum_formula(n), odd_even_sums_loop(n), odd_even_sums_formula(n))
```

<!-- output -->
```text
10 55 55 55 (25, 30) (25, 30)
5 15 15 15 (9, 6) (9, 6)
1 1 1 1 (1, 0) (1, 0)
0 0 0 0 (0, 0) (0, 0)
100 5050 5050 5050 (2500, 2550) (2500, 2550)
```
<!-- /output -->

</details>
