# 第 3 章 數字題【常考】

| # | 題目 | 優先級 |
|---|---|---|
| 3.1 | [FizzBuzz](#31-fizzbuzz常考) | 【常考】 |
| 3.2 | [判斷質數](#32-判斷質數常考) | 【常考】 |
| 3.3 | [最大公因數與最小公倍數](#33-最大公因數與最小公倍數常考) | 【常考】 |
| 3.4 | [反轉整數與回文數](#34-反轉整數與回文數常考) | 【常考】 |
| 3.5 | [1 到 n 的總和與奇偶數和](#35-1-到-n-的總和與奇偶數和常考) | 【常考】 |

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
<summary>思路</summary>

- **規律**：`i % 3 == 0` 就是 3 的倍數；同時是 3 和 5 的倍數，就是 15 的倍數。`if` / `elif` 要從最嚴格的條件開始：15 → 3 → 5 → 其他。
- **接字串的寫法**：3 的倍數接上 `"Fizz"`、5 的倍數接上 `"Buzz"`，兩個都是就自然變成 `"FizzBuzz"`，不用管判斷順序，規則變多也好加。
- **變化題**：閏年也是同一招，從最特殊的規則先判斷：400 的倍數是、100 的倍數不是、4 的倍數是。
- **最常見的錯**：先判斷 3 的倍數，15 會被當成 `"Fizz"`；`range(n)` 從 0 開始，0 是任何數的倍數，而且少了 n 本身。

</details>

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

print(fizzbuzz_if(15))
```

<!-- output -->
```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```
<!-- /output -->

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

print(fizzbuzz_concat(15))
```

<!-- output -->
```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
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

變化題：列出 2 到 n 之間所有的質數。

<details>
<summary>思路</summary>

- **規律**：n < 2 直接 False；從 2 開始試，只要 `n % i == 0` 就不是質數，全部試完才回傳 True。
- **為什麼試到根號 n 就夠**：因數成對出現（12 = 2 × 6 = 3 × 4），比較小的那個不會超過根號 n，所以只要試到 `i * i <= n`，O(√n)。
- **變化題**：列出 n 以內的質數用篩法：找到一個質數，就把它的倍數從 `i * i` 開始全部劃掉。
- **最常見的錯**：條件寫成 `i * i < n` 漏了等號，25 會被當成質數；`return True` 放在迴圈裡面，只試了 2 就下結論。

</details>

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

print([n for n in range(20) if is_prime_basic(n)])
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19]
```
<!-- /output -->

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

print([n for n in range(20) if is_prime_sqrt(n)], is_prime_sqrt(25))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19] False
```
<!-- /output -->

</details>

<details>
<summary>變化題</summary>

**變化題：列出 n 以內的質數（篩法）**（O(n log log n) 時間、O(n) 空間）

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

print(primes_sieve(30), primes_sieve(1))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29] []
```
<!-- /output -->

</details>

---

## 3.3 最大公因數與最小公倍數【常考】

<!-- solution: ch03_03_gcd_lcm -->

> 練習：[`practice/ch03_03_gcd_lcm.py`](practice/ch03_03_gcd_lcm.py) · 自我檢查：`python3 scripts/check.py ch03_03`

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
<summary>思路</summary>

- **規律**：輾轉相除，gcd(a, b) = gcd(b, a % b)，一直做到 b 是 0，這時的 a 就是答案。`a % b` 一定比 b 小，所以一定會停。
- **lcm**：a × b = gcd × lcm，所以 lcm = a // gcd × b，先除再乘，中間的數字比較小。
- **也可以**：從 `min(a, b)` 往下試，第一個同時整除兩個數的就是答案，O(min(a, b))；內建是 `math.gcd`。
- **最常見的錯**：lcm 直接用 a × b，那是公倍數，但不一定是最小的。

</details>

<details>
<summary>解法</summary>

**最大公因數：輾轉相除法**（O(log min(a, b)) 時間、O(1) 空間）

```python
def gcd_euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(gcd_euclid(12, 18), gcd_euclid(7, 5), gcd_euclid(0, 5))
```

<!-- output -->
```text
6 1 5
```
<!-- /output -->

**最小公倍數**（O(log min(a, b)) 時間、O(1) 空間）

```python
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return a // gcd_euclid(a, b) * b

print(lcm(4, 6), lcm(7, 5), lcm(0, 5))
```

<!-- output -->
```text
12 35 0
```
<!-- /output -->

</details>

---

## 3.4 反轉整數與回文數【常考】

<!-- solution: ch03_04_reverse_integer -->

> 練習：[`practice/ch03_04_reverse_integer.py`](practice/ch03_04_reverse_integer.py) · 自我檢查：`python3 scripts/check.py ch03_04`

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
<summary>思路</summary>

- **規律**：先記下正負號、x 取絕對值；`x % 10` 拿個位數，`result = result * 10 + 個位數`，`x //= 10` 去掉個位數，做到 x 是 0。
- **回文數**：負數直接 False；把數字反轉再跟原本的比。反轉時 x 會一路除到 0，所以要先把原本的值存起來。
- **用內建**：轉成字串，`str(abs(x))[::-1]` 再 `int()`；回文就是 `s == s[::-1]`。
- **最常見的錯**：負數沒有取絕對值，`while x > 0` 一開始就不成立，直接回傳 0；字串版沒處理負號，`"-123"` 反轉是 `"321-"`，`int()` 會報錯。

</details>

<details>
<summary>解法</summary>

**反轉整數：用 % 10 一位一位拿出來**（O(位數) 時間、O(1) 空間）

```python
def reverse_int_math(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    result = 0
    while x > 0:
        result = result * 10 + x % 10
        x //= 10
    return sign * result

print(reverse_int_math(123), reverse_int_math(-123), reverse_int_math(120), reverse_int_math(0))
```

<!-- output -->
```text
321 -321 21 0
```
<!-- /output -->

**回文數：反轉整個數字再比較**（O(位數) 時間、O(1) 空間）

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

print([is_palindrome_num_math(x) for x in (121, 123, -121, 10, 0)])
```

<!-- output -->
```text
[True, False, False, False, True]
```
<!-- /output -->

</details>

---

## 3.5 1 到 n 的總和與奇偶數和【常考】

<!-- solution: ch03_05_sum_odd_even -->

> 練習：[`practice/ch03_05_sum_odd_even.py`](practice/ch03_05_sum_odd_even.py) · 自我檢查：`python3 scripts/check.py ch03_05`

### 題目

1. 回傳 1 + 2 + … + n。
2. 回傳 `(1 到 n 的奇數和, 1 到 n 的偶數和)`。

| 輸入 | 總和 | 奇偶數和 |
|---|---|---|
| `n = 10` | `55` | `(25, 30)` |
| `n = 5` | `15` | `(9, 6)` |
| `n = 0` | `0` | `(0, 0)` |

<details>
<summary>思路</summary>

- **規律**：迴圈從 `total = 0` 開始，加上 1 到 n。公式是 `n * (n + 1) // 2`，n 和 n + 1 一定有一個是偶數，所以一定整除。
- **奇偶數和**：迴圈裡用 `i % 2` 分兩堆加。也有公式：奇數有 (n + 1) // 2 個，和是個數的平方。
- **最常見的錯**：公式用 `/` 會得到 float，n 很大時精度不夠會算錯；整數除法要用 `//`。

</details>

<details>
<summary>解法</summary>

**總和，解法一：迴圈**（O(n) 時間、O(1) 空間）

```python
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print(sum_loop(10), sum_loop(0))
```

<!-- output -->
```text
55 0
```
<!-- /output -->

**總和，解法二：公式**（O(1) 時間、O(1) 空間）

```python
def sum_formula(n):
    return n * (n + 1) // 2

print(sum_formula(10), sum_formula(0))
```

<!-- output -->
```text
55 0
```
<!-- /output -->

**奇偶數和：迴圈**（O(n) 時間、O(1) 空間）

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

print(odd_even_sums_loop(10), odd_even_sums_loop(5), odd_even_sums_loop(0))
```

<!-- output -->
```text
(25, 30) (9, 6) (0, 0)
```
<!-- /output -->

</details>
