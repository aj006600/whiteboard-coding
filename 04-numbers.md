# 第 4 章 數字題【常考】

> **一句話重點**：數字題的工具只有三個：`n % k == 0` 判斷整除、`n % 10` 拿個位數、`n // 10` 去掉個位數。剩下的就是把**迴圈範圍**想清楚（含不含 n、從 0 還是 1 開始），以及先問清楚 0、1、負數怎麼處理。

這章的題目幾乎都在考同一組運算，先把它們看熟：

```python
n = 1234
print(n % 10, n // 10)
print(12 % 3 == 0, 12 % 5 == 0)
print(7 % 2, 8 % 2)
```

<!-- output -->
```text
4 123
True False
1 0
```
<!-- /output -->

| 想做的事 | 寫法 | 例子 |
|---|---|---|
| 判斷 n 是不是 k 的倍數 | `n % k == 0` | `12 % 3 == 0` 是 `True` |
| 判斷奇偶 | `n % 2 == 1` 是奇數 | `7 % 2` 是 `1` |
| 拿個位數 | `n % 10` | `1234 % 10` 是 `4` |
| 去掉個位數 | `n // 10` | `1234 // 10` 是 `123` |
| 在數字後面接一位數 | `result * 10 + d` | `43 * 10 + 2` 是 `432` |

負數用 `%`、`//` 結果跟直覺不同（`-1 // 10` 是 `-1`），所以處理位數的題目都**先取絕對值**，原因見[第 3 章 3.7](03-recursion.md#37-數字各位數加總必考)。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 4.1 | [FizzBuzz](#41-fizzbuzz常考) | 【常考】 | 15 的倍數要最先判斷；或把 Fizz、Buzz 接起來，就不用管順序 |
| 4.2 | [判斷質數](#42-判斷質數常考) | 【常考】 | n < 2 直接 False；只要試到 `i * i <= n` |
| 4.3 | [列出 n 以內的質數](#43-列出-n-以內的質數常考) | 【常考】 | 篩法：找到質數就把它的倍數劃掉，從 `i * i` 開始劃 |
| 4.4 | [最大公因數與最小公倍數](#44-最大公因數與最小公倍數常考) | 【常考】 | 輾轉相除：`a, b = b, a % b` 到 b 是 0；lcm = a // gcd × b |
| 4.5 | [反轉整數](#45-反轉整數常考) | 【常考】 | `result = result * 10 + x % 10`；負號另外處理 |
| 4.6 | [判斷回文數](#46-判斷回文數常考) | 【常考】 | 負數不是回文；反轉前先把原本的數字存起來 |
| 4.7 | [判斷閏年](#47-判斷閏年常考) | 【常考】 | 400 的倍數是、100 的倍數不是、4 的倍數是；從最特殊的規則先判斷 |
| 4.8 | [1 到 n 的總和與奇偶數和](#48-1-到-n-的總和與奇偶數和常考) | 【常考】 | 總和 n(n+1)/2 要用 `//`；奇數有 (n+1)//2 個，和是個數的平方 |

---

## 4.1 FizzBuzz【常考】

<!-- solution: ch04_01_fizzbuzz -->

> 練習：[`practice/ch04_01_fizzbuzz.py`](practice/ch04_01_fizzbuzz.py) · 自我檢查：`python3 scripts/check.py ch04_01`

### 1. 題目

回傳 1 到 n 的字串 list：3 的倍數換成 `"Fizz"`，5 的倍數換成 `"Buzz"`，同時是 3 和 5 的倍數換成 `"FizzBuzz"`，其他的放數字本身（轉成字串）。

| 輸入 | 輸出 |
|---|---|
| `n = 5` | `["1", "2", "Fizz", "4", "Buzz"]` |
| `n = 15` | 前 14 個之後，最後一個是 `"FizzBuzz"` |
| `n = 0` | `[]` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- **15 的倍數要先判斷**。如果先檢查 3 的倍數，15 會被當成 `"Fizz"` 就結束了。
- 從 **1** 開始，到 **n（含）** 結束。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 要回傳 list，還是直接印出來？ | 回傳和 print 寫法不同 | 回傳字串 list，要印再一行一行 print |
| 數字要轉成字串嗎？ | list 裡混著 int 和 str，比對時會不相等 | 全部是字串 |
| n 是 0 時回傳什麼？ | 邊界 | 空 list |

</details>

### 3. 規律與做法

- 「是 3 的倍數」就是 `i % 3 == 0`。
- 「同時是 3 和 5 的倍數」就是「是 15 的倍數」，`i % 15 == 0`。
- **解法一**：`if` / `elif` 由最嚴格的條件開始判斷：15 → 3 → 5 → 其他。
- **解法二**：不用 `elif`，3 的倍數就接上 `"Fizz"`，5 的倍數就接上 `"Buzz"`，兩個都是自然就變成 `"FizzBuzz"`；最後還是空字串才放數字。這樣不用煩惱判斷順序，規則變多也好加。

### 4. 程式

**解法一：if / elif，15 的倍數最先判斷**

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

**解法二：把字串接起來**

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

題目如果說「印出來」，就一行一行 print：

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

### 5. 複雜度

時間 O(n)，每個數字判斷常數次；空間 O(n)，存回傳的 list。

**一句話怎麼講**：「每個數字做固定幾次取餘數，時間 O(n)；回傳的 list 有 n 個元素，空間 O(n)。」

### 6. 常見錯誤

**錯誤 1：先判斷 3 的倍數**

<details>
<summary>程式和執行結果</summary>

```python
def fizzbuzz_wrong_order(n):
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        elif i % 15 == 0:
            result.append("FizzBuzz")
        else:
            result.append(str(i))
    return result

print(fizzbuzz_wrong_order(15)[-1], fizzbuzz_if(15)[-1])
```

<!-- output -->
```text
Fizz FizzBuzz
```
<!-- /output -->

</details>

15 在第一個 `if` 就被攔下來了，`FizzBuzz` 那一支永遠不會執行。

**錯誤 2：`range(n)` 從 0 開始**

<details>
<summary>程式和執行結果</summary>

```python
def fizzbuzz_from_zero(n):
    result = []
    for i in range(n):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result

print(fizzbuzz_from_zero(5))
print(fizzbuzz_if(5))
```

<!-- output -->
```text
['FizzBuzz', '1', '2', 'Fizz', '4']
['1', '2', 'Fizz', '4', 'Buzz']
```
<!-- /output -->

</details>

0 是任何數的倍數，所以第一個變成 `"FizzBuzz"`，而且少了 n 本身。要寫 `range(1, n + 1)`。

**錯誤 3：數字沒有轉成字串**

<details>
<summary>程式和執行結果</summary>

```python
def fizzbuzz_no_str(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result

print(fizzbuzz_no_str(5))
print(fizzbuzz_no_str(5) == fizzbuzz_if(5))
```

<!-- output -->
```text
[1, 2, 'Fizz', 4, 'Buzz']
False
```
<!-- /output -->

</details>

印出來看起來差不多，但 `1` 和 `"1"` 不相等，測試會失敗。

### 7. 追問與變化題

**追問 1：再加一條規則，7 的倍數要接上 `"Bazz"`？**

<details>
<summary>答案</summary>

解法二的好處就在這裡：不用重排判斷順序。規則多的時候，乾脆把規則放進 list：

```python
def fizzbuzz_rules(n, rules):
    result = []
    for i in range(1, n + 1):
        word = ""
        for k, text in rules:
            if i % k == 0:
                word += text
        if word == "":
            word = str(i)
        result.append(word)
    return result

rules = [(3, "Fizz"), (5, "Buzz"), (7, "Bazz")]
print(fizzbuzz_rules(21, rules)[-1], fizzbuzz_rules(105, rules)[-1])
```

<!-- output -->
```text
FizzBazz FizzBuzzBazz
```
<!-- /output -->

如果用解法一的 `if` / `elif`，三條規則的組合有 7 種，要寫 7 個條件而且順序不能錯。

</details>

**追問 2：不准用 `%`？**

<details>
<summary>答案</summary>

用兩個計數器，每一圈加 1，數到 3（或 5）就歸零：

```python
def fizzbuzz_counters(n):
    result = []
    c3 = 0
    c5 = 0
    for i in range(1, n + 1):
        c3 += 1
        c5 += 1
        word = ""
        if c3 == 3:
            word += "Fizz"
            c3 = 0
        if c5 == 5:
            word += "Buzz"
            c5 = 0
        if word == "":
            word = str(i)
        result.append(word)
    return result

print(fizzbuzz_counters(15) == fizzbuzz_if(15))
```

<!-- output -->
```text
True
```
<!-- /output -->

</details>

### 8. 開場三句

我先確認一下，是回傳 1 到 n 的字串 list 而不是直接印出來，而且數字也要轉成字串，對嗎？我的做法是從 1 跑到 n，用除以 3 和除以 5 的餘數判斷倍數。要注意同時是 3 和 5 的倍數的情況，所以我會先判斷 15 的倍數，或是乾脆把 Fizz 和 Buzz 接起來，這樣就不用管順序。

---

## 4.2 判斷質數【常考】

<!-- solution: ch04_02_is_prime -->

> 練習：[`practice/ch04_02_is_prime.py`](practice/ch04_02_is_prime.py) · 自我檢查：`python3 scripts/check.py ch04_02`

### 1. 題目

判斷整數 n 是不是質數：大於 1，而且只能被 1 和自己整除。

| 輸入 | 輸出 |
|---|---|
| `n = 7` | `True` |
| `n = 9` | `False` |
| `n = 2` | `True` |
| `n = 1` | `False` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

**容易看錯的地方**

- **1 不是質數**，0 和負數也不是。忘了處理的話，迴圈一次都不跑，會直接回傳 True。
- 2 是質數，而且是唯一的偶數質數。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 會給 0、1、負數嗎？ | 要先擋掉 | 會，都回傳 False |
| n 最大多少？ | 很大時要用根號 n 的版本 | 可能很大 |
| 只判斷一個數，還是很多個？ | 很多個時改用篩法（見 [4.3](#43-列出-n-以內的質數常考)） | 只判斷一個 |

</details>

### 3. 規律與做法

- 先處理 n < 2：直接回傳 False。
- **解法一**：i 從 2 試到 n-1，只要 `n % i == 0` 就回傳 False；全部試完都沒有，回傳 True。
- **解法二**：i 只試到 `i * i <= n`。用 `i * i <= n` 而不是 `i <= sqrt(n)`，不需要 import，也沒有小數誤差。**等號不能漏**：25 = 5 × 5，要試到 5 才抓得到。

### 4. 程式

**解法一：從 2 試到 n - 1**

```python
def is_prime_basic(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
```

**解法二：只試到根號 n**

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一 | O(n) | O(1) |
| 解法二 | O(√n) | O(1) |

**一句話怎麼講**：「因數是成對出現的，比較小的那個一定不超過根號 n，所以只要試到根號 n，時間從 O(n) 降到 O(√n)。」

### 6. 常見錯誤

**錯誤 1：條件寫成 `i * i < n`，漏了等號**

<details>
<summary>程式和執行結果</summary>

```python
def is_prime_lt(n):
    if n < 2:
        return False
    i = 2
    while i * i < n:
        if n % i == 0:
            return False
        i += 1
    return True

print(is_prime_lt(25), is_prime_lt(9), is_prime_lt(49))
```

<!-- output -->
```text
True True True
```
<!-- /output -->

</details>

質數的平方全部被判成質數。

**錯誤 2：沒有處理 n < 2**

<details>
<summary>程式和執行結果</summary>

```python
def is_prime_no_guard(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print(is_prime_no_guard(1), is_prime_no_guard(0), is_prime_no_guard(-5))
```

<!-- output -->
```text
True True True
```
<!-- /output -->

</details>

`range(2, 1)` 是空的，迴圈不跑，直接走到 `return True`。

**錯誤 3：在迴圈裡太早回傳 True**

<details>
<summary>程式和執行結果</summary>

```python
def is_prime_early_return(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
        else:
            return True
    return True

print([k for k in range(2, 20) if is_prime_early_return(k)])
```

<!-- output -->
```text
[2, 3, 5, 7, 9, 11, 13, 15, 17, 19]
```
<!-- /output -->

</details>

只試了 2 就下結論，所以所有奇數都變成質數。「是質數」要**全部試完**才能確定，`return True` 要放在迴圈外面。

### 7. 追問與變化題

**追問 1：還能再快一點嗎？**

<details>
<summary>答案</summary>

2 以外的偶數都不是質數，所以先處理 2，之後只試奇數，次數再少一半（還是 O(√n)）：

```python
def is_prime_odd(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

print([k for k in range(30) if is_prime_odd(k)])
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
<!-- /output -->

</details>

**追問 2：要判斷 1 到 100 萬每個數是不是質數？**

<details>
<summary>答案</summary>

一個一個呼叫是 O(n√n)。改用篩法一次找出全部，O(n log log n)，見 [4.3](#43-列出-n-以內的質數常考)。

</details>

### 8. 開場三句

我先確認一下，質數是大於 1、只能被 1 和自己整除的數，所以 0、1 和負數我都直接回傳 False，對嗎？最直覺的做法是從 2 試到 n 減 1，只要有一個能整除就不是質數。不過因數是成對出現的，比較小的那個一定不超過根號 n，所以我只要試到 i 乘 i 小於等於 n 就好。

---

## 4.3 列出 n 以內的質數【常考】

<!-- solution: ch04_03_primes_up_to -->

> 練習：[`practice/ch04_03_primes_up_to.py`](practice/ch04_03_primes_up_to.py) · 自我檢查：`python3 scripts/check.py ch04_03`

### 1. 題目

回傳 2 到 n（含 n）之間所有的質數，由小到大。

| 輸入 | 輸出 |
|---|---|
| `n = 10` | `[2, 3, 5, 7]` |
| `n = 2` | `[2]` |
| `n = 1` | `[]` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 包不包含 n？ | n 剛好是質數時答案差一個 | 包含 |
| n < 2 回傳什麼？ | 邊界 | 空 list |
| n 最大多少？ | n 大時一個一個判斷太慢，要用篩法 | 可能到百萬 |

</details>

### 3. 規律與做法

- **解法一**：k 從 2 跑到 n，每個都用 4.2 的方法判斷一次，是質數就加進答案。
- **解法二（篩法）**：開一個長度 `n + 1` 的 list，`prime[k]` 代表 k 還沒被劃掉。i 從 2 跑到 n：如果 `prime[i]` 還是 True，i 就是質數，加進答案，再把 `i * i`、`i * i + i`、… 都設成 False。
- 篩法的好處：每個合數只會被它的質因數劃掉，不用對每個數都從頭試除。

### 4. 程式

**解法一：每個數字都判斷一次**（`is_prime` 同 4.2 解法二）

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

**解法二：篩法**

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

- `range(i * i, n + 1, i)`：從 `i * i` 開始，每次跳 i 格，`n + 1` 才會包含 n。
- n < 2 時 `range(2, n + 1)` 是空的，直接回傳空 list。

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：逐一判斷 | O(n√n) | O(1)（不算答案） |
| 解法二：篩法 | O(n log log n)，幾乎是 O(n) | O(n)（`prime` list） |

**一句話怎麼講**：「逐一判斷是 n 個數各試到根號 n，O(n√n)；篩法每個合數只被它的質因數劃掉，大約 O(n log log n)，代價是要一個長度 n 的 list。」

### 6. 常見錯誤

**錯誤 1：`range` 的終點少了 n**

<details>
<summary>程式和執行結果</summary>

```python
def primes_sieve_wrong_end(n):
    prime = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n, i):
                prime[j] = False
    return result

print(primes_sieve_wrong_end(25))
print(primes_sieve(25))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 25]
[2, 3, 5, 7, 11, 13, 17, 19, 23]
```
<!-- /output -->

</details>

劃倍數時用 `range(i * i, n, i)`，n 本身永遠不會被劃掉，25 就變成質數了。

**錯誤 2：list 只開 n 格**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error IndexError -->

```python
def primes_sieve_short_list(n):
    prime = [True] * n
    result = []
    for i in range(2, n + 1):
        if prime[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return result

print(primes_sieve_short_list(10))
```

<!-- output -->
```text
IndexError: list assignment index out of range
```
<!-- /output -->

</details>

`[True] * n` 的索引是 0 到 n-1，要用到 `prime[n]` 就要開 `n + 1` 格。

### 7. 追問與變化題

**追問 1：只要知道 n 以內有幾個質數？**

<details>
<summary>答案</summary>

一樣用篩法，最後回傳長度，或者在迴圈裡計數就好，不用存 list：

```python
def count_primes(n):
    prime = [True] * (n + 1)
    count = 0
    for i in range(2, n + 1):
        if prime[i]:
            count += 1
            for j in range(i * i, n + 1, i):
                prime[j] = False
    return count

print(count_primes(10), count_primes(100), count_primes(1))
```

<!-- output -->
```text
4 25 0
```
<!-- /output -->

LeetCode 204 是「小於 n」，不含 n，要先問清楚。

</details>

**追問 2：要前 k 個質數，不知道 n 是多少？**

<details>
<summary>答案</summary>

不知道上限就不能開篩法的 list，改用解法一的想法，一個一個試，找到 k 個就停：

```python
def first_k_primes(k):
    result = []
    n = 2
    while len(result) < k:
        if is_prime(n):
            result.append(n)
        n += 1
    return result

print(first_k_primes(10))
```

<!-- output -->
```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
<!-- /output -->

</details>

### 8. 開場三句

我先確認一下，是回傳 2 到 n 之間、包含 n 的所有質數，n 小於 2 就回傳空的 list，對嗎？最直覺的做法是每個數都用試除法判斷一次，但這樣是 n 根號 n。我會改用篩法，從 2 開始，找到一個質數就把它的倍數全部劃掉，最後沒被劃掉的就是質數。

---

## 4.4 最大公因數與最小公倍數【常考】

<!-- solution: ch04_04_gcd_lcm -->

> 練習：[`practice/ch04_04_gcd_lcm.py`](practice/ch04_04_gcd_lcm.py) · 自我檢查：`python3 scripts/check.py ch04_04`

### 1. 題目

- `gcd(a, b)`：同時整除 a 和 b 的最大整數（Greatest Common Divisor）。
- `lcm(a, b)`：同時是 a 和 b 倍數的最小正整數（Least Common Multiple）；有一個是 0 時回傳 0。

| 輸入 | 輸出 |
|---|---|
| `gcd(12, 18)` | `6` |
| `gcd(7, 5)` | `1` |
| `gcd(0, 5)` | `5` |
| `lcm(4, 6)` | `12` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `math.gcd` 嗎？ | 可以的話一行就好 | 不行，要自己寫 |
| 會有 0 嗎？ | gcd(0, 5) 是 5、gcd(0, 0) 是 0；lcm 有 0 時是 0 | 會 |
| 會有負數嗎？ | 負數要先取絕對值 | 都 >= 0 |

</details>

### 3. 規律與做法

- **解法一**：d 從 `min(a, b)` 往下試，第一個同時整除 a 和 b 的就是最大公因數。有一個是 0 時迴圈不會跑，答案是另一個數。
- **解法二（輾轉相除法）**：gcd(a, b) = gcd(b, a % b)，一直做到 b 是 0，這時的 a 就是答案。
  - 為什麼成立：能同時整除 a 和 b 的數，也一定能整除 `a % b`（a 減掉 b 的倍數剩下的部分），所以兩組數字的公因數完全一樣。
  - 為什麼會停：`a % b` 一定比 b 小，數字每一輪都變小，最後一定會到 0。
- **lcm**：a × b = gcd × lcm，所以 lcm = a × b ÷ gcd。寫成 `a // gcd * b`，先除再乘，中間的數字比較小。

### 4. 程式

**用內建**

```python
import math


def gcd_builtin(a, b):
    return math.gcd(a, b)
```

**解法一：從比較小的數往下試**

```python
def gcd_loop(a, b):
    for d in range(min(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return d
    return max(a, b)
```

**解法二：輾轉相除法**

```python
def gcd_euclid(a, b):
    while b != 0:
        a, b = b, a % b
    return a
```

**最小公倍數**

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

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：往下試 | O(min(a, b)) | O(1) |
| 解法二：輾轉相除 | O(log min(a, b)) | O(1) |
| lcm | 跟 gcd 一樣 | O(1) |

**一句話怎麼講**：「往下試最多要試 min(a, b) 次；輾轉相除每兩輪數字至少減半，所以是 O(log n)。」

### 6. 常見錯誤

**錯誤 1：lcm 忘了除以 gcd**

<details>
<summary>程式和執行結果</summary>

```python
def lcm_wrong(a, b):
    return a * b

print(lcm_wrong(4, 6), lcm(4, 6))
```

<!-- output -->
```text
24 12
```
<!-- /output -->

</details>

a × b 是公倍數，但不一定是**最小的**；只有兩數互質（gcd 是 1）時才剛好相等。

**錯誤 2：往下試時沒有試到 1**

<details>
<summary>程式和執行結果</summary>

```python
def gcd_loop_wrong(a, b):
    for d in range(min(a, b), 1, -1):
        if a % d == 0 and b % d == 0:
            return d
    return max(a, b)

print(gcd_loop_wrong(7, 5), gcd_loop(7, 5))
```

<!-- output -->
```text
7 1
```
<!-- /output -->

</details>

`range(..., 1, -1)` 停在 2，互質的兩個數找不到答案，掉到最後的 `return max(a, b)`。倒著數的 `range` 終點要寫 0 才會包含 1。

**錯誤 3：迴圈條件裡先算 `a % b`**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error ZeroDivisionError -->

```python
def gcd_check_mod_first(a, b):
    while a % b != 0:
        a, b = b, a % b
    return b

print(gcd_check_mod_first(12, 18))
print(gcd_check_mod_first(5, 0))
```

<!-- output -->
```text
6
ZeroDivisionError: integer modulo by zero
```
<!-- /output -->

</details>

一般情況是對的，但 b 是 0 時 `a % b` 直接報錯。條件寫 `while b != 0` 就不會有這個問題。

### 7. 追問與變化題

**追問 1：三個以上的數字的 gcd？**

<details>
<summary>答案</summary>

gcd(a, b, c) = gcd(gcd(a, b), c)，從左到右兩兩算：

```python
def gcd_many(nums):
    result = 0
    for x in nums:
        result = gcd_euclid(result, x)
    return result

print(gcd_many([12, 18, 24]), gcd_many([7, 14, 21]), gcd_many([5]))
```

<!-- output -->
```text
6 7 5
```
<!-- /output -->

`result` 從 0 開始，因為 gcd(0, x) = x。

</details>

**追問 2：輾轉相除可以寫成遞迴嗎？**

<details>
<summary>答案</summary>

```python
def gcd_recursive(a, b):
    if b == 0:
        return a
    return gcd_recursive(b, a % b)

print(gcd_recursive(48, 180))
```

<!-- output -->
```text
12
```
<!-- /output -->

終止條件是 b 等於 0，跟迴圈版的 `while b != 0` 是同一件事。

</details>

**追問 3：lcm 為什麼寫成 `a // gcd * b`，不寫 `a * b // gcd`？**

<details>
<summary>答案</summary>

兩個結果一樣，但先除的話中間的數字比較小。Python 的 int 不會溢位，所以差別不大；在 C++、Java 這類整數有上限的語言，`a * b` 可能先溢位。面試時講得出這點是加分。

</details>

### 8. 開場三句

我先確認一下，輸入都是大於等於 0 的整數，而且不能用 math.gcd，對嗎？最直覺的做法是從兩個數比較小的那個往下試，第一個能同時整除的就是最大公因數。比較快的是輾轉相除法，一直把 a、b 換成 b 和 a 除以 b 的餘數，直到 b 變成 0，最小公倍數再用 a 乘 b 除以最大公因數算出來。

---

## 4.5 反轉整數【常考】

<!-- solution: ch04_05_reverse_integer -->

> 練習：[`practice/ch04_05_reverse_integer.py`](practice/ch04_05_reverse_integer.py) · 自我檢查：`python3 scripts/check.py ch04_05`

### 1. 題目

把整數的位數倒過來，負數保留負號，反轉後開頭的 0 會消失。

| 輸入 | 輸出 |
|---|---|
| `123` | `321` |
| `-123` | `-321` |
| `120` | `21` |
| `0` | `0` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以轉成字串嗎？ | 轉字串最簡單，面試官常要用數學做 | 兩種都寫 |
| 負數怎麼處理？ | 負號不是數字，要另外處理 | 保留負號 |
| 結尾的 0 呢？ | 120 反轉是 021，也就是 21 | 消失 |
| 有範圍限制嗎？ | LeetCode 7 規定超出 32 位元範圍要回傳 0 | 沒有（見追問 1） |

</details>

### 3. 規律與做法

- **轉字串**：`str(abs(x))[::-1]` 反轉，再 `int()` 轉回來（開頭的 0 自動消失），最後補上負號。
- **用數學**：
  - 先記下正負號，x 取絕對值。
  - `x % 10` 拿個位數，`result = result * 10 + 個位數`，`x //= 10` 去掉個位數，做到 x 是 0。
  - 結尾的 0 會讓 result 在一開始乘 10 加 0，還是 0，所以自然消失。

### 4. 程式

**用內建：轉成字串再反轉**

```python
def reverse_int_str(x):
    sign = -1 if x < 0 else 1
    return sign * int(str(abs(x))[::-1])
```

**不用內建：用 % 10 一位一位拿出來**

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

### 5. 複雜度

時間 O(位數) = O(log x)，每一圈去掉一位數；空間 O(1)（字串版要 O(位數) 存字串）。

**一句話怎麼講**：「每一圈處理一位數，跑的次數是位數，也就是 O(log n)，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：字串版沒有處理負號**

<details>
<summary>程式和執行結果</summary>

<!-- verify: error ValueError -->

```python
def reverse_int_str_no_sign(x):
    return int(str(x)[::-1])

print(reverse_int_str_no_sign(123))
print(reverse_int_str_no_sign(-123))
```

<!-- output -->
```text
321
ValueError: invalid literal for int() with base 10: '321-'
```
<!-- /output -->

</details>

`str(-123)` 反轉是 `"321-"`，負號跑到最後面，`int()` 認不得。

**錯誤 2：數學版沒有取絕對值**

<details>
<summary>程式和執行結果</summary>

```python
def reverse_int_no_abs(x):
    result = 0
    while x > 0:
        result = result * 10 + x % 10
        x //= 10
    return result

print(reverse_int_no_abs(-123), reverse_int_math(-123))
```

<!-- output -->
```text
0 -321
```
<!-- /output -->

</details>

負數時 `x > 0` 一開始就是 False，直接回傳 0。條件改成 `x != 0` 也不行，負數用 `//` 永遠不會到 0（見[第 3 章 3.7](03-recursion.md#37-數字各位數加總必考)），會變成無窮迴圈。

**錯誤 3：忘了乘 10**

<details>
<summary>程式和執行結果</summary>

```python
def reverse_int_no_shift(x):
    result = 0
    while x > 0:
        result = result + x % 10
        x //= 10
    return result

print(reverse_int_no_shift(123))
```

<!-- output -->
```text
6
```
<!-- /output -->

</details>

只有加沒有乘 10，算出來的是各位數字的和，不是反轉。

### 7. 追問與變化題

**追問 1：超出 32 位元整數範圍要回傳 0（LeetCode 7）？**

<details>
<summary>答案</summary>

Python 的 int 沒有上限，不會自己溢位，所以要自己檢查：

```python
def reverse_int_32(x):
    result = reverse_int_math(x)
    if result < -2 ** 31 or result > 2 ** 31 - 1:
        return 0
    return result

print(reverse_int_math(1534236469))
print(reverse_int_32(123), reverse_int_32(1534236469), reverse_int_32(-2147483412))
```

<!-- output -->
```text
9646324351
321 0 -2143847412
```
<!-- /output -->

1534236469 反轉是 9646324351，超過 2³¹ - 1（2147483647），回傳 0。

</details>

**追問 2：要保留開頭的 0（120 → "021"）？**

<details>
<summary>答案</summary>

那就不能轉回 int，直接回傳字串：

```python
print(str(120)[::-1], str(1000)[::-1])
```

<!-- output -->
```text
021 0001
```
<!-- /output -->

</details>

### 8. 開場三句

我先確認一下，負數要保留負號，反轉後開頭的 0 直接消失，例如 120 變成 21，對嗎？最簡單的做法是取絕對值轉成字串反轉，再轉回整數補上負號。如果不能轉字串，我就用除以 10 的餘數一位一位拿出來，每次把答案乘 10 再加上這一位。

---

## 4.6 判斷回文數【常考】

<!-- solution: ch04_06_palindrome_number -->

> 練習：[`practice/ch04_06_palindrome_number.py`](practice/ch04_06_palindrome_number.py) · 自我檢查：`python3 scripts/check.py ch04_06`

### 1. 題目

判斷整數 x 正著讀和倒著讀是不是一樣。負數不是回文（`"-121"` 倒過來是 `"121-"`）。

| 輸入 | 輸出 |
|---|---|
| `121` | `True` |
| `123` | `False` |
| `-121` | `False` |
| `10` | `False` |
| `0` | `True` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 負數算不算？ | 負號只在前面，倒過來不一樣 | 不是回文 |
| 可以轉成字串嗎？ | LeetCode 9 的進階要求是不轉字串 | 兩種都寫 |
| 個位數呢？ | 一位數一定是回文，包括 0 | 是 |

</details>

### 3. 規律與做法

- **轉字串**：負數直接 False；`s == s[::-1]`。
- **用數學**：跟 [4.5](#45-反轉整數常考) 一樣把整個數字反轉，再跟原本的比。反轉的過程會把 x 一路除到 0，所以**要先把原本的值存起來**。

### 4. 程式

**用內建：轉成字串比較**

```python
def is_palindrome_num_str(x):
    if x < 0:
        return False
    s = str(x)
    return s == s[::-1]
```

**不用內建：反轉整個數字再比較**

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

### 5. 複雜度

時間 O(位數) = O(log x)；數學版空間 O(1)，字串版 O(位數)。

**一句話怎麼講**：「把位數全部走一遍，時間 O(log n)；用數學反轉的話不用額外的字串，空間 O(1)。」

### 6. 常見錯誤

**錯誤 1：沒有先存原本的 x**

<details>
<summary>程式和執行結果</summary>

```python
def is_palindrome_num_lost(x):
    if x < 0:
        return False
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    return reversed_num == x

print(is_palindrome_num_lost(121), is_palindrome_num_lost(0))
```

<!-- output -->
```text
False True
```
<!-- /output -->

</details>

迴圈結束時 x 已經是 0，等於拿反轉後的數字跟 0 比，只有 0 本身會是 True。

**錯誤 2：用 `reversed()` 當成反轉後的字串**

<details>
<summary>程式和執行結果</summary>

```python
def is_palindrome_num_reversed(x):
    s = str(x)
    return s == reversed(s)

print(is_palindrome_num_reversed(121))
print(type(reversed("121")))
```

<!-- output -->
```text
False
<class 'reversed'>
```
<!-- /output -->

</details>

`reversed()` 回傳的是迭代器，不是字串，跟字串比較永遠是 False。要用 `s[::-1]` 或 `"".join(reversed(s))`。

### 7. 追問與變化題

**追問 1：只反轉一半可以嗎？**

<details>
<summary>答案</summary>

可以，而且反轉的數字不會比原本大（在有溢位問題的語言很重要）。一直從 x 拿個位數接到 `half`，直到 `half >= x`，這時剛好反轉了一半：

```python
def is_palindrome_num_half(x):
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    half = 0
    while x > half:
        half = half * 10 + x % 10
        x //= 10
    return x == half or x == half // 10

print([is_palindrome_num_half(x) for x in (121, 1221, 123, 10, 0, 7)])
```

<!-- output -->
```text
[True, True, False, False, True, True]
```
<!-- /output -->

- 位數是偶數（1221）：最後 `x` 是 12、`half` 是 12，相等。
- 位數是奇數（121）：最後 `x` 是 1、`half` 是 12，中間那位在 `half` 的個位數，`half // 10` 去掉它再比。
- 結尾是 0 的數（例如 10）要先擋掉：反轉時結尾的 0 會消失，不擋的話最後的比較會把 10 誤判成回文。

</details>

**追問 2：如果是字串的回文（例如忽略大小寫和標點）？**

<details>
<summary>答案</summary>

那是[第 5 章「判斷回文」](05-strings.md#52-判斷回文常考)：用左右兩個指標往中間比，遇到不是英數字的字元就跳過。

</details>

### 8. 開場三句

我先確認一下，負數一律不是回文，個位數包括 0 都是回文，對嗎？最直接的做法是轉成字串，跟反過來的字串比。如果不能轉字串，我就用反轉整數的方法把數字倒過來，但要記得先把原本的值存起來，因為反轉的過程會把 x 一路除到 0。

---

## 4.7 判斷閏年【常考】

<!-- solution: ch04_07_leap_year -->

> 練習：[`practice/ch04_07_leap_year.py`](practice/ch04_07_leap_year.py) · 自我檢查：`python3 scripts/check.py ch04_07`

### 1. 題目

判斷西元 `year` 是不是閏年。規則：

1. 能被 4 整除是閏年，
2. 但能被 100 整除的不是，
3. 但能被 400 整除的又是。

| 輸入 | 輸出 |
|---|---|
| `2024` | `True` |
| `2023` | `False` |
| `1900` | `False` |
| `2000` | `True` |

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 規則是 4、100、400 這三條嗎？ | 很多人只記得「4 年一閏」 | 是 |
| 可以用 `calendar.isleap` 嗎？ | 標準函式庫就有 | 不行，要自己寫 |
| 年份會是 0 或負數嗎？ | 西元前的曆法不同 | 正整數 |

</details>

### 3. 規律與做法

三條規則一條比一條特殊，**從最特殊的開始判斷**：

1. 400 的倍數 → 一定是。
2. 剩下的如果是 100 的倍數 → 一定不是。
3. 剩下的如果是 4 的倍數 → 是。
4. 其他 → 不是。

寫成一個運算式：「是 4 的倍數」**而且**「不是 100 的倍數，**或**是 400 的倍數」。

### 4. 程式

**解法一：一層一層的 if**

```python
def is_leap_if(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
```

**解法二：一個布林運算式**

```python
def is_leap_bool(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

```python
for year in [2024, 2023, 1900, 2000, 2100]:
    print(year, is_leap_if(year), is_leap_bool(year))
```

<!-- output -->
```text
2024 True True
2023 False False
1900 False False
2000 True True
2100 False False
```
<!-- /output -->

### 5. 複雜度

時間 O(1)、空間 O(1)，最多做三次取餘數。

**一句話怎麼講**：「最多三次取餘數，時間和空間都是 O(1)。」

### 6. 常見錯誤

**錯誤 1：先判斷 4 的倍數**

<details>
<summary>程式和執行結果</summary>

```python
def is_leap_wrong_order(year):
    if year % 4 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 400 == 0:
        return True
    return False

print(is_leap_wrong_order(1900), is_leap_if(1900))
```

<!-- output -->
```text
True False
```
<!-- /output -->

</details>

1900 在第一個 `if` 就回傳 True，後面「100 的倍數不是」那條永遠沒機會執行。跟 FizzBuzz 一樣：**先判斷最特殊的情況**。

**錯誤 2：忘了 400 那條**

<details>
<summary>程式和執行結果</summary>

```python
def is_leap_no_400(year):
    return year % 4 == 0 and year % 100 != 0

print(is_leap_no_400(2000), is_leap_bool(2000))
```

<!-- output -->
```text
False True
```
<!-- /output -->

</details>

### 7. 追問與變化題

**追問 1：標準函式庫有現成的嗎？**

<details>
<summary>答案</summary>

`calendar.isleap`：

```python
import calendar

print(calendar.isleap(2000), calendar.isleap(1900), calendar.isleap(2024))
```

<!-- output -->
```text
True False True
```
<!-- /output -->

面試先問能不能用；能用的話直接用，再講一次規則證明你懂。

</details>

**追問 2：某年的 2 月有幾天？列出某段期間的閏年？**

<details>
<summary>答案</summary>

```python
def feb_days(year):
    if is_leap_if(year):
        return 29
    return 28

print(feb_days(2024), feb_days(2023))
print([y for y in range(1896, 1913) if is_leap_bool(y)])
```

<!-- output -->
```text
29 28
[1896, 1904, 1908, 1912]
```
<!-- /output -->

1900 不在列表裡，1896 之後下一個閏年是 1904。

</details>

### 8. 開場三句

我先確認一下規則，4 的倍數是閏年，但 100 的倍數不是，400 的倍數又是，對嗎？這三條規則一條比一條特殊，所以我會從最特殊的開始判斷，先看 400，再看 100，最後看 4。也可以寫成一個運算式，是 4 的倍數，而且不是 100 的倍數或是 400 的倍數。

---

## 4.8 1 到 n 的總和與奇偶數和【常考】

<!-- solution: ch04_08_sum_odd_even -->

> 練習：[`practice/ch04_08_sum_odd_even.py`](practice/ch04_08_sum_odd_even.py) · 自我檢查：`python3 scripts/check.py ch04_08`

### 1. 題目

1. 回傳 1 + 2 + … + n。
2. 回傳 `(1 到 n 的奇數和, 1 到 n 的偶數和)`。

| 輸入 | 總和 | 奇偶數和 |
|---|---|---|
| `n = 10` | `55` | `(25, 30)` |
| `n = 5` | `15` | `(9, 6)` |
| `n = 0` | `0` | `(0, 0)` |

迴圈版的 1 加到 n（`sum_loop`）和遞迴版在[第 0 章](00-basics.md)，這裡講公式和奇偶數和。

### 2. 開口先確認

<details>
<summary>要先確認的事</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 會是 0 或負數嗎？ | 0 的總和是 0；負數沒有定義 | n >= 0 |
| n 會很大嗎？ | 很大時用公式，O(1) | 可能很大 |
| 奇偶數和要用什麼格式回傳？ | tuple 的順序要講好 | (奇數和, 偶數和) |

</details>

### 3. 規律與做法

- **總和**：`n * (n + 1) // 2`。用 `//`，n 和 n + 1 一定有一個是偶數，所以一定整除。
- **奇偶數和，迴圈**：從 1 跑到 n，`i % 2 == 1` 加到奇數和，否則加到偶數和。
- **奇偶數和，公式**：算出奇數和偶數各有幾個，代進上面兩個公式。

### 4. 程式

**總和公式**

```python
def sum_formula(n):
    return n * (n + 1) // 2
```

**奇偶數和，解法一：迴圈**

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

**奇偶數和，解法二：公式**

```python
def odd_even_sums_formula(n):
    odd_count = (n + 1) // 2
    even_count = n // 2
    return odd_count * odd_count, even_count * (even_count + 1)
```

```python
for n in [10, 5, 1, 0, 100]:
    print(n, sum_formula(n), odd_even_sums_loop(n), odd_even_sums_formula(n))
```

<!-- output -->
```text
10 55 (25, 30) (25, 30)
5 15 (9, 6) (9, 6)
1 1 (1, 0) (1, 0)
0 0 (0, 0) (0, 0)
100 5050 (2500, 2550) (2500, 2550)
```
<!-- /output -->

### 5. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 迴圈 | O(n) | O(1) |
| 公式 | O(1) | O(1) |

**一句話怎麼講**：「迴圈要跑 n 次是 O(n)；用公式只做幾次乘除，是 O(1)。」

### 6. 常見錯誤

**錯誤 1：公式用 `/`**

<details>
<summary>程式和執行結果</summary>

```python
def sum_formula_float(n):
    return n * (n + 1) / 2

print(sum_formula_float(10), sum_formula(10))
n = 10 ** 20
print(sum_formula_float(n) == sum_formula(n))
```

<!-- output -->
```text
55.0 55
False
```
<!-- /output -->

</details>

`/` 一定回傳 float：小的 n 只是多了 `.0`，很大的 n 會因為 float 的精度不夠而算錯。整數除法要用 `//`。

**錯誤 2：奇數的個數用 `n // 2`**

<details>
<summary>程式和執行結果</summary>

```python
def odd_sum_wrong_count(n):
    odd_count = n // 2
    return odd_count * odd_count

print([odd_sum_wrong_count(n) for n in range(1, 6)])
print([odd_even_sums_formula(n)[0] for n in range(1, 6)])
```

<!-- output -->
```text
[0, 1, 1, 4, 4]
[1, 1, 4, 4, 9]
```
<!-- /output -->

</details>

n 是偶數時剛好對，n 是奇數時少算了 n 本身。拿 n = 1 代進去最快發現：1 到 1 有 1 個奇數，`1 // 2` 卻是 0。

### 7. 追問與變化題

**追問 1：1 到 n 之間 3 或 5 的倍數的和？**

<details>
<summary>答案</summary>

迴圈版直接判斷；公式版是「3 的倍數和 + 5 的倍數和 - 15 的倍數和」（15 的倍數被加了兩次，要扣掉一次）。k 的倍數和 = k × (1 + 2 + … + n // k)：

```python
def multiples_sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        if i % 3 == 0 or i % 5 == 0:
            total += i
    return total


def multiples_sum_formula(n):
    def sum_of_multiples(k):
        return k * sum_formula(n // k)
    return sum_of_multiples(3) + sum_of_multiples(5) - sum_of_multiples(15)

print(multiples_sum_loop(15), multiples_sum_formula(15))
print(multiples_sum_loop(999), multiples_sum_formula(999))
```

<!-- output -->
```text
60 60
233168 233168
```
<!-- /output -->

</details>

**追問 2：不能用公式也不能用迴圈？**

<details>
<summary>答案</summary>

用遞迴：1 加到 n = n + (1 加到 n-1)，見[第 0 章](00-basics.md)的 `sum_recursive`。面試官問這題通常是想看你懂不懂遞迴的終止條件。

</details>

### 8. 開場三句

我先確認一下，n 是大於等於 0 的整數，奇偶數和用一個 tuple 回傳，奇數和在前面，對嗎？總和的部分，頭尾配對每一對都是 n 加 1，總共 n 除以 2 對，所以公式是 n 乘 n 加 1 再整除 2，要用整數除法。奇偶數和可以用迴圈判斷餘數分兩堆加，也可以用公式，前 k 個奇數的和是 k 的平方，前 m 個偶數的和是 m 乘 m 加 1。
