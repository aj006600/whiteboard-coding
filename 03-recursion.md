# 第 3 章 遞推與遞迴【必考】

> **一句話重點**：先想「最後一步」。要站上第 n 階，最後一步不是跨 1 階就是跨 2 階，所以 f(n) = f(n-1) + f(n-2)。照公式寫遞迴最好懂，但會重複計算；把算過的存起來（記憶化），或從小算到大（迴圈），時間就從 O(2^n) 降到 O(n)。

這章的題目都長一個樣子：**第 n 個答案可以用前面幾個答案算出來**。解題固定走四步：

1. **小數字手算**：把 f(1)、f(2)、f(3)… 一個一個列出來。
2. **找遞推式**：f(n) 跟前面哪幾項有關？想「最後一步」或「最後一個數字」。
3. **定終止條件**：最小的幾個 n 直接回傳答案，遞迴才停得下來。
4. **選寫法**：遞迴 → 記憶化 → 迴圈存 list → 只留幾個變數，一路改進。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 3.1 | [爬樓梯](#31-爬樓梯必考) | 【必考】 | 最後一步跨 1 或跨 2，f(n) = f(n-1) + f(n-2)；兩個變數 O(n) 時間、O(1) 空間 |
| 3.2 | [一次可以走 1、2、3 階](#32-爬樓梯變化一次可以走-123-階必考) | 【必考】 | 多加一項 f(n-3)；終止條件改成「剛好走到 0 算 1 種，走過頭算 0 種」 |
| 3.3 | [每階有成本，求最小成本](#33-爬樓梯變化每階有成本求最小成本加分) | 【加分】 | 加總換成取 min：best(i) = min(從 i-1 上來, 從 i-2 上來) |
| 3.4 | [費氏數列](#34-費氏數列必考) | 【必考】 | 爬樓梯的原型；爬樓梯的 f(n) 就是費氏的 F(n+1) |
| 3.5 | [階乘](#35-階乘必考) | 【必考】 | n! = n × (n-1)!，0! = 1；遞迴只有一條鏈，不會重複計算 |
| 3.6 | [次方](#36-次方必考) | 【必考】 | 迴圈乘 exp 次是 O(n)；次方減半（快速冪）是 O(log n) |
| 3.7 | [數字各位數加總](#37-數字各位數加總必考) | 【必考】 | `% 10` 拿個位數、`// 10` 去掉個位數；負數先取絕對值 |

---

## 3.1 爬樓梯【必考】

<!-- solution: ch03_01_climb_stairs -->

> 練習：[`practice/ch03_01_climb_stairs.py`](practice/ch03_01_climb_stairs.py) · 自我檢查：`python3 scripts/check.py ch03_01`

### 1. 題目

有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `n = 1` | `1` | 1 |
| `n = 2` | `2` | 1+1、2 |
| `n = 3` | `3` | 1+1+1、1+2、2+1 |
| `n = 5` | `8` | |

### 2. 開口先確認

**容易看錯的地方**

- **順序不同就算不同走法**：1+2 和 2+1 是兩種。當成「組合」來數，答案會完全不一樣。
- 問的是**有幾種走法**，不是「最少走幾步」。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 最小是多少？會給 0 嗎？ | 決定終止條件怎麼寫 | n >= 1 |
| n 最大到多少？ | n 很大時，純遞迴會慢到跑不完，記憶化遞迴會超過 Python 的遞迴深度上限 | n <= 45（LeetCode 的範圍） |
| 一次只能走 1 或 2 階嗎？ | 變化題最常改這裡（見 [3.2](#32-爬樓梯變化一次可以走-123-階必考)） | 只有 1、2 |
| 回傳數量就好，還是要列出每一種走法？ | 列出走法是另一題，複雜度完全不同 | 只要數量 |

### 3. 小數字手算

先不要想公式，把 1 到 5 階的走法全部列出來：

<!-- gen: table((["n", "所有走法", "幾種"], [[n, "、".join(step_orders(n)), len(step_orders(n))] for n in range(1, 6)])) -->

| n | 所有走法 | 幾種 |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1+1、2 | 2 |
| 3 | 1+1+1、1+2、2+1 | 3 |
| 4 | 1+1+1+1、1+1+2、1+2+1、2+1+1、2+2 | 5 |
| 5 | 1+1+1+1+1、1+1+1+2、1+1+2+1、1+2+1+1、1+2+2、2+1+1+1、2+1+2、2+2+1 | 8 |

<!-- /gen -->

幾種走法這一欄是 1、2、3、5、8。從第 3 項開始，**每一項都是前兩項的和**：3 = 1 + 2、5 = 2 + 3、8 = 3 + 5。

為什麼？把 5 階的 8 種走法**依最後一步分成兩組**：

<!-- gen: table(by_last_step(5)) -->

| 最後一步 | 去掉最後一步之後 | 幾種 |
|---|---|---|
| 跨 1 階（從第 4 階上來） | 1+1+1+1、1+1+2、1+2+1、2+1+1、2+2 | 5 |
| 跨 2 階（從第 3 階上來） | 1+1+1、1+2、2+1 | 3 |

<!-- /gen -->

- 最後一步跨 1 階的那組，去掉最後一步，剩下的剛好就是「走到第 4 階」的所有走法。
- 最後一步跨 2 階的那組，去掉最後一步，剩下的剛好就是「走到第 3 階」的所有走法。
- 兩組不會重疊（最後一步不同），也沒有漏掉（最後一步只有這兩種可能）。

所以「走到第 5 階的走法數」=「走到第 4 階的走法數」+「走到第 3 階的走法數」。

### 4. 規律與做法

**遞推式**：f(n) = f(n-1) + f(n-2)

- **白話**：要站上第 n 階，最後一步只可能從第 n-1 階跨 1 階上來，或從第 n-2 階跨 2 階上來。
- **終止條件**：f(1) = 1、f(2) = 2。從第 3 階開始才用公式。

有了遞推式，寫法有四種，一個比一個省：

| 寫法 | 做法 | 缺點 |
|---|---|---|
| 解法一：遞迴 | 照公式直接寫 | 同一個 f(k) 被算很多次，n 一大就跑不完 |
| 解法二：記憶化遞迴 | 算過的存進 dict，下次直接查 | 要 O(n) 空間；n 太大會超過遞迴深度上限 |
| 解法三：迴圈存 list | 從 f(1) 算到 f(n)，每格只算一次 | 要 O(n) 空間存整個 list |
| 解法四：兩個變數 | f(i) 只需要前兩項，所以只留兩個數字 | 沒有，面試的最終版 |

### 5. 程式

**解法一：遞迴**（最直覺，照公式寫）

```python
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)
```

**為什麼會重複計算**：把 `climb_recursive(5)` 的呼叫樹畫出來（每個節點的 `→` 後面是回傳值）：

<!-- gen: calls(climb_recursive(5)) -->

```text
climb_recursive(5) → 8
├── climb_recursive(4) → 5
│   ├── climb_recursive(3) → 3
│   │   ├── climb_recursive(2) → 2
│   │   └── climb_recursive(1) → 1
│   └── climb_recursive(2) → 2   ← 重複
└── climb_recursive(3) → 3   ← 重複
    ├── climb_recursive(2) → 2   ← 重複
    └── climb_recursive(1) → 1   ← 重複

共呼叫 9 次，其中 4 次的參數之前已經算過
```

<!-- /gen -->

`climb_recursive(3)` 整棵子樹被算了兩次，`climb_recursive(2)` 被算了三次。n 越大，重複的子樹越多，呼叫次數是指數成長（n 每多 5，次數就變成 11 倍左右）：

<!-- gen: table((["n", "答案", "呼叫次數"], [[n, climb_two_vars(n), call_count(climb_recursive, n)] for n in (5, 10, 15, 20, 25)])) -->

| n | 答案 | 呼叫次數 |
|---|---|---|
| 5 | 8 | 9 |
| 10 | 89 | 109 |
| 15 | 987 | 1219 |
| 20 | 10946 | 13529 |
| 25 | 121393 | 150049 |

<!-- /gen -->

**解法二：記憶化**（算過的存起來）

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

- `memo` 是一個 dict：key 是 n，value 是 f(n)。
- `memo=None` 再在函式裡建新的 dict，不要寫成 `memo={}`：預設值只會建立一次，所有呼叫會共用同一個 dict。

同樣畫 n = 5 的呼叫樹。第二次遇到 `climb_memo(3)` 時直接查表回傳，底下不再展開：

<!-- gen: calls(climb_memo(5), show_args=["n"]) -->

```text
climb_memo(5) → 8
├── climb_memo(4) → 5
│   ├── climb_memo(3) → 3
│   │   ├── climb_memo(2) → 2
│   │   └── climb_memo(1) → 1
│   └── climb_memo(2) → 2   ← 重複
└── climb_memo(3) → 3   ← 重複

共呼叫 7 次，其中 2 次的參數之前已經算過
```

<!-- /gen -->

**解法三：迴圈存 list**（從小算到大）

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

- list 開 `n + 1` 格，讓 `ways[i]` 剛好對應第 i 階，`ways[0]` 用不到。
- `range(3, n + 1)` 才會跑到 n（含頭不含尾）。

**解法四：只用兩個變數**（面試的最終版）

```python
def climb_two_vars(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n + 1):
        a, b = b, a + b
    return b
```

- 進迴圈前：`a` 是 f(1)、`b` 是 f(2)。
- 每一圈結束後：`a` 是 f(i-1)、`b` 是 f(i)。
- `a, b = b, a + b` 會**先算完右邊**（舊的 `b` 和舊的 `a + b`），再同時指定給左邊，所以不會用到改到一半的值。

四種寫法的答案一樣：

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

### 6. 逐行追蹤

拿 `climb_two_vars(5)` 一行一行走。「行」是函式裡的第幾行（`def` 是第 1 行），「結果」欄是條件判斷的真假、迴圈結束或回傳值，右邊是**這一行執行完**之後的變數值：

<!-- gen: trace(climb_two_vars(5), show=["i", "a", "b"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | a | b |
|---|---|---|---|---|---|---|
| 1 | 2 | `if n <= 2:` | False |  |  |  |
| 2 | 4 | `a, b = 1, 2` |  |  | 1 | 2 |
| 3 | 5 | `for i in range(3, n + 1):` |  | 3 | 1 | 2 |
| 4 | 6 | `a, b = b, a + b` |  | 3 | 2 | 3 |
| 5 | 5 | `for i in range(3, n + 1):` |  | 4 | 2 | 3 |
| 6 | 6 | `a, b = b, a + b` |  | 4 | 3 | 5 |
| 7 | 5 | `for i in range(3, n + 1):` |  | 5 | 3 | 5 |
| 8 | 6 | `a, b = b, a + b` |  | 5 | 5 | 8 |
| 9 | 5 | `for i in range(3, n + 1):` | 迴圈結束 | 5 | 5 | 8 |
| 10 | 7 | `return b` | 8 | 5 | 5 | 8 |

<!-- /gen -->

看 `a`、`b` 這兩欄：(1, 2) → (2, 3) → (3, 5) → (5, 8)，每一圈往前推一格，跟手算的 1、2、3、5、8 一樣。

解法三的 list 是怎麼填滿的（只列出 `ways[i] = ...` 這一行）：

<!-- gen: trace(climb_list(5), show=["i", "ways"], lines=["ways[i] = ways[i - 1] + ways[i - 2]"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | ways |
|---|---|---|---|---|---|
| 1 | 8 | `ways[i] = ways[i - 1] + ways[i - 2]` |  | 3 | [0, 1, 2, 3, 0, 0] |
| 2 | 8 | `ways[i] = ways[i - 1] + ways[i - 2]` |  | 4 | [0, 1, 2, 3, 5, 0] |
| 3 | 8 | `ways[i] = ways[i - 1] + ways[i - 2]` |  | 5 | [0, 1, 2, 3, 5, 8] |

<!-- /gen -->

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | O(2^n)（每層分兩支） | O(n)（遞迴最深 n 層） |
| 解法二：記憶化 | O(n)（每個 n 只算一次） | O(n)（dict + 遞迴深度） |
| 解法三：迴圈存 list | O(n) | O(n) |
| 解法四：兩個變數 | O(n) | O(1) |

**一句話怎麼講**：「純遞迴每次分兩支，而且會重複算，大約是 O(2 的 n 次方)；記憶化或迴圈讓每一階只算一次，是 O(n)；因為只需要前兩項，用兩個變數就把空間降到 O(1)。」

> 純遞迴精確一點是 O(1.618^n)（黃金比例），面試說「指數級，上限 O(2^n)」就夠了。

### 8. 常見錯誤

**錯誤 1：終止條件只寫 `n == 1`**

<!-- verify: error RecursionError -->

```python
def climb_wrong_base(n):
    if n == 1:
        return 1
    return climb_wrong_base(n - 1) + climb_wrong_base(n - 2)

print(climb_wrong_base(3))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

`climb_wrong_base(2)` 會去算 `climb_wrong_base(0)`，0 再往下變成 -1、-2……永遠碰不到 `n == 1`，直到超過遞迴深度上限。**終止條件要擋住所有會往下走到的值**，這題是 1 和 2。

**錯誤 2：迴圈少跑一圈（差一錯誤）**

```python
def climb_off_by_one(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n):
        a, b = b, a + b
    return b

print(climb_off_by_one(5), climb_two_vars(5))
```

<!-- output -->
```text
5 8
```
<!-- /output -->

`range(3, n)` 不包含 n，少算了最後一階，回傳的是 f(4)。

**錯誤 3：把同時更新拆成兩行**

```python
def climb_split_update(n):
    if n <= 2:
        return n
    a, b = 1, 2
    for i in range(3, n + 1):
        a = b
        b = a + b
    return b

print(climb_split_update(5), climb_two_vars(5))
```

<!-- output -->
```text
16 8
```
<!-- /output -->

`a = b` 之後，第二行的 `a + b` 用到的已經是新的 `a`，等於 `b + b`，每一圈都只是翻倍。要嘛用 `a, b = b, a + b` 同時更新，要嘛先用暫存變數：`total = a + b`、`a = b`、`b = total`。

**錯誤 4：n 很大還用純遞迴**

答案沒錯，但呼叫次數是指數成長（見第 5 部分的表），n = 45 時要好幾十億次，面試現場等不到結果。寫完遞迴一定要主動講「這會重複計算」，再改成迴圈。

### 9. 追問與變化題

**追問 1：n = 45 時，純遞迴要呼叫幾次？**

<details>
<summary>答案</summary>

呼叫次數滿足 calls(n) = 1 + calls(n-1) + calls(n-2)（自己這一次，加上兩個子呼叫），calls(1) = calls(2) = 1。用迴圈算：

```python
calls = {1: 1, 2: 1}
for k in range(3, 46):
    calls[k] = 1 + calls[k - 1] + calls[k - 2]
print(calls[5], calls[25], calls[45])
```

<!-- output -->
```text
9 150049 2269806339
```
<!-- /output -->

n = 5 和 25 跟第 5 部分實際數到的次數一樣；n = 45 要呼叫二十幾億次。

</details>

**追問 2：n = 5000 時，記憶化遞迴和迴圈版會怎樣？**

<details>
<summary>答案</summary>

記憶化遞迴要一路遞迴到底才開始回傳，深度大約是 n，超過 Python 預設的遞迴深度上限（1000）：

<!-- verify: error RecursionError -->

```python
print(climb_memo(5000))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

迴圈版沒有遞迴，沒有這個問題。Python 的 int 沒有上限，答案是一個很長的數字：

```python
print(len(str(climb_two_vars(5000))), "位數")
```

<!-- output -->
```text
1045 位數
```
<!-- /output -->

所以 n 可能很大時，用迴圈版。

</details>

**追問 3：n = 0 要回傳什麼？**

<details>
<summary>答案</summary>

題目通常保證 n >= 1，所以先問。這份解答會回傳 0（`if n <= 2: return n`）。如果面試官說「站在原地不動也算一種」，就回傳 1，這也是 3.2 的遞迴把 f(0) 定成 1 的原因。重點是**主動講出你的假設**。

</details>

**變化 1：一次可以走 1、2 或 3 階？**

<details>
<summary>答案</summary>

最後一步多一種可能，遞推式多一項：f(n) = f(n-1) + f(n-2) + f(n-3)。完整解法見 [3.2](#32-爬樓梯變化一次可以走-123-階必考)。

</details>

**變化 2：有些階壞掉不能踩？**

<details>
<summary>答案</summary>

壞掉的那階走法數直接是 0，其他照算。用 list 寫最清楚，`ways[0] = 1` 代表「起點有 1 種走法」：

```python
def climb_with_broken(n, broken):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        if i in broken:
            continue
        ways[i] = ways[i - 1]
        if i >= 2:
            ways[i] += ways[i - 2]
    return ways[n]

print(climb_with_broken(5, set()), climb_with_broken(5, {2}), climb_with_broken(5, {2, 3}))
```

<!-- output -->
```text
8 2 0
```
<!-- /output -->

第 2 和第 3 階都壞掉時，從第 1 階最多跨到第 3 階，到不了第 4 階，所以是 0 種。`broken` 用 set，`i in broken` 是 O(1)。

</details>

**變化 3：要列出每一種走法，不只是數量？**

<details>
<summary>答案</summary>

改成回傳 list：走到 0 階有一種走法（什麼都不走，空的 list），其他的就是「先走 1 或 2 階，再接上剩下階數的每一種走法」。

```python
def list_ways(n):
    if n == 0:
        return [[]]
    result = []
    for step in (1, 2):
        if step <= n:
            for rest in list_ways(n - step):
                result.append([step] + rest)
    return result

print(list_ways(4))
```

<!-- output -->
```text
[[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
```
<!-- /output -->

走法的數量本身是指數成長，所以這題光是輸出就要指數時間，沒辦法更快。

</details>

**變化 4：為什麼這題跟費氏數列一樣？**

<details>
<summary>答案</summary>

遞推式一樣，只是起點不同。費氏是 0、1、1、2、3、5、8，爬樓梯是 1、2、3、5、8，所以爬樓梯的 f(n) 就是費氏的 F(n+1)。見 [3.4](#34-費氏數列必考)。

</details>

### 10. 邊寫邊講的講稿

好，我先確認一下題目：有 n 階樓梯，每次可以走一階或兩階，問走到頂端總共有幾種走法。我想先確認兩件事，第一，一加二和二加一算不算兩種不同的走法？第二，n 最小是一嗎，最大大概多少？好，那我就假設順序不同算不同走法，n 至少是一。

我先用小的數字手算。一階只有一種。兩階有兩種，一加一，或直接跨兩階。三階我列出來，一一一、一二、二一，三種。四階是五種，五階是八種。一、二、三、五、八，看起來從第三項開始，每一項都是前兩項的和。

為什麼會這樣，我從最後一步來想。要站上第 n 階，最後一步只有兩種可能：從第 n 減一階跨一階上來，或是從第 n 減二階跨兩階上來。這兩組不會重疊，也不會漏掉，而走到第 n 減一階有幾種走法，最後再跨一階的走法就有幾種。所以走到第 n 階的走法數，等於走到 n 減一階的加上走到 n 減二階的。終止條件是一階一種、兩階兩種。

我先寫最直覺的遞迴。如果 n 小於等於二，就直接回傳 n，不然就回傳 n 減一的結果加上 n 減二的結果。

不過這樣寫會重複計算。像 n 等於五，會去算四和三，算四的時候又會再算一次三，同一個值被算好幾次，呼叫次數是指數成長，大約是二的 n 次方。

所以我改成從小算到大的迴圈。因為每一項只需要前兩項，我不用存整個陣列，只要兩個變數 a 和 b，代表前兩階的走法數。一開始 a 是一、b 是二，然後 i 從三跑到 n，每一圈把 a 和 b 同時更新成 b 和 a 加 b。這裡要注意一定要同時更新，如果拆成兩行，第二行用到的 a 已經被改掉了。最後回傳 b。

我拿 n 等於五走一遍。一開始 a 是一、b 是二。i 等於三，變成二和三；i 等於四，變成三和五；i 等於五，變成五和八。迴圈結束，回傳八，跟剛剛手算的一樣。n 等於一或二的時候，第一行就直接回傳，不會進迴圈。

複雜度的部分，遞迴版是指數級；迴圈版每一階只算一次，時間是 O(n)，空間只用兩個變數，是 O(1)。如果想保留遞迴的寫法，也可以用一個字典把算過的結果存起來，時間一樣是 O(n)，但空間要 O(n)，而且 n 很大的時候會超過 Python 的遞迴深度上限，所以我會選迴圈版。

---

## 3.2 爬樓梯變化：一次可以走 1、2、3 階【必考】

<!-- solution: ch03_02_climb_stairs_123 -->

> 練習：[`practice/ch03_02_climb_stairs_123.py`](practice/ch03_02_climb_stairs_123.py) · 自我檢查：`python3 scripts/check.py ch03_02`

### 1. 題目

有 n 階樓梯，每次可以走 1、2 或 3 階，走到頂端有幾種走法？

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `n = 1` | `1` | 1 |
| `n = 2` | `2` | 1+1、2 |
| `n = 3` | `4` | 1+1+1、1+2、2+1、3 |
| `n = 4` | `7` | |
| `n = 5` | `13` | |

### 2. 開口先確認

**容易看錯的地方**

- 照抄 3.1 的終止條件 `if n <= 2: return n` 會錯：f(3) 要用到 f(0)，而 f(0) 不是 0（見常見錯誤 1）。
- 一樣是順序不同算不同走法。

**該反問的邊界**

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 最小是多少？ | 決定終止條件 | n >= 1 |
| 能走的步數會不會再變？例如 1、3、5？ | 如果會變，直接寫通用版（步數當參數） | 先寫 1、2、3，再提通用版 |

### 3. 小數字手算

<!-- gen: table((["n", "所有走法", "幾種"], [[n, "、".join(step_orders(n, (1, 2, 3))), len(step_orders(n, (1, 2, 3)))] for n in range(1, 5)])) -->

| n | 所有走法 | 幾種 |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1+1、2 | 2 |
| 3 | 1+1+1、1+2、2+1、3 | 4 |
| 4 | 1+1+1+1、1+1+2、1+2+1、1+3、2+1+1、2+2、3+1 | 7 |

<!-- /gen -->

4 階的 7 種，一樣依最後一步分組：

<!-- gen: table(by_last_step(4, (1, 2, 3))) -->

| 最後一步 | 去掉最後一步之後 | 幾種 |
|---|---|---|
| 跨 1 階（從第 3 階上來） | 1+1+1、1+2、2+1、3 | 4 |
| 跨 2 階（從第 2 階上來） | 1+1、2 | 2 |
| 跨 3 階（從第 1 階上來） | 1 | 1 |

<!-- /gen -->

7 = 4 + 2 + 1，分別是走到第 3、2、1 階的走法數。最後一組「跨 3 階」是從第 1 階上來的，也就是 f(1)。

### 4. 規律與做法

**遞推式**：f(n) = f(n-1) + f(n-2) + f(n-3)

終止條件最容易寫錯。3.1 用「f(1) = 1、f(2) = 2」當起點，這題如果照抄，算 f(3) 時會用到 f(0)。比較不會錯的想法是：

- **剛好走到第 0 階（也就是已經到頂了）算 1 種**：什麼都不走，這本身就是一種走法。
- **走過頭（n < 0）算 0 種**：這條路不存在。

這樣一來，遞迴不用特別處理 n = 1、2、3，所有情況都用同一條公式，**步數再怎麼變都不用改終止條件**。

迴圈版也一樣：`ways[0] = 1`，然後每一階把「可以跨上來的那幾階」加總。

### 5. 程式

**解法一：遞迴**

```python
def climb3_recursive(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return climb3_recursive(n - 1) + climb3_recursive(n - 2) + climb3_recursive(n - 3)
```

**解法二：迴圈，每一階加總「從哪幾階可以跨上來」**（改進版，也是通用版）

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

把 `(1, 2, 3)` 換成任何步數組合都能用，這就是追問 1 的答案。

**解法三：只留最後三個數字**

```python
def climb3_three_vars(n):
    if n <= 2:
        return n
    a, b, c = 1, 1, 2
    for i in range(3, n + 1):
        a, b, c = b, c, a + b + c
    return c
```

`a, b, c` 一開始是 f(0)、f(1)、f(2)，每一圈往前推一格。n = 1、2 時答案剛好等於 n，所以可以直接回傳。

```python
for n in range(1, 8):
    print(n, climb3_recursive(n), climb3_list(n), climb3_three_vars(n))
```

<!-- output -->
```text
1 1 1 1
2 2 2 2
3 4 4 4
4 7 7 7
5 13 13 13
6 24 24 24
7 44 44 44
```
<!-- /output -->

### 6. 逐行追蹤

`climb3_list(4)`，只列出 `ways[i] += ways[i - step]` 這一行（也就是每次真的加上去的時候）：

<!-- gen: trace(climb3_list(4), show=["i", "step", "ways"], lines=["ways[i] += ways[i - step]"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | step | ways |
|---|---|---|---|---|---|---|
| 1 | 7 | `ways[i] += ways[i - step]` |  | 1 | 1 | [1, 1, 0, 0, 0] |
| 2 | 7 | `ways[i] += ways[i - step]` |  | 2 | 1 | [1, 1, 1, 0, 0] |
| 3 | 7 | `ways[i] += ways[i - step]` |  | 2 | 2 | [1, 1, 2, 0, 0] |
| 4 | 7 | `ways[i] += ways[i - step]` |  | 3 | 1 | [1, 1, 2, 2, 0] |
| 5 | 7 | `ways[i] += ways[i - step]` |  | 3 | 2 | [1, 1, 2, 3, 0] |
| 6 | 7 | `ways[i] += ways[i - step]` |  | 3 | 3 | [1, 1, 2, 4, 0] |
| 7 | 7 | `ways[i] += ways[i - step]` |  | 4 | 1 | [1, 1, 2, 4, 4] |
| 8 | 7 | `ways[i] += ways[i - step]` |  | 4 | 2 | [1, 1, 2, 4, 6] |
| 9 | 7 | `ways[i] += ways[i - step]` |  | 4 | 3 | [1, 1, 2, 4, 7] |

<!-- /gen -->

- i = 1 時只有 step = 1 符合 `i - step >= 0`，所以只加一次。
- i = 3 開始，三種步數都可以，每一階加三次。
- 最後 `ways[4]` 是 7。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | O(3^n)（每層分三支） | O(n) |
| 解法二：迴圈存 list | O(n × k)，k 是步數有幾種（這題 k = 3，就是 O(n)） | O(n) |
| 解法三：三個變數 | O(n) | O(1) |

**一句話怎麼講**：「遞迴每層分三支，是 O(3 的 n 次方)；迴圈每一階看三個前面的值，是 O(n)；只留最後三個數字的話空間是 O(1)。」

### 8. 常見錯誤

**錯誤 1：照抄 3.1 的終止條件**

```python
def climb3_wrong_base(n):
    if n <= 2:
        return n
    return climb3_wrong_base(n - 1) + climb3_wrong_base(n - 2) + climb3_wrong_base(n - 3)

print(climb3_wrong_base(3), climb3_recursive(3))
```

<!-- output -->
```text
3 4
```
<!-- /output -->

f(3) = f(2) + f(1) + f(0)，這個寫法的 f(0) 回傳 0，少算了「直接跨 3 階」那一種。

**錯誤 2：忘了檢查 `i - step >= 0`**

```python
def climb3_no_check(n):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in (1, 2, 3):
            ways[i] += ways[i - step]
    return ways[n]

print([climb3_no_check(n) for n in range(1, 6)])
print([climb3_list(n) for n in range(1, 6)])
```

<!-- output -->
```text
[3, 6, 4, 7, 13]
[1, 2, 4, 7, 13]
```
<!-- /output -->

`i - step` 變成負數時，Python 不會報錯，而是**從 list 的尾巴倒著取**（`ways[-1]` 是最後一格）。n 小的時候會讀到已經填好的格子，答案變大；n 大一點時尾巴剛好都還是 0，答案又「碰巧」是對的。沒有錯誤訊息、有時對有時錯，這種錯最難抓，所以測試一定要包含 n = 1、2 這種邊界。

### 9. 追問與變化題

**追問 1：如果可以走的步數是參數，例如 `steps = [1, 3, 5]`？**

<details>
<summary>答案</summary>

把解法二的 `(1, 2, 3)` 換成參數就好：

```python
def climb_steps(n, steps):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        for step in steps:
            if i - step >= 0:
                ways[i] += ways[i - step]
    return ways[n]

print(climb_steps(5, [1, 2]), climb_steps(5, [1, 2, 3]), climb_steps(5, [1, 3, 5]))
```

<!-- output -->
```text
8 13 5
```
<!-- /output -->

`steps = [1, 2]` 就是 3.1 的答案。時間是 O(n × 步數種類)。

</details>

**追問 2：n = 30 時遞迴版要多久？**

<details>
<summary>答案</summary>

每層分三支，呼叫次數大約是 3 的 n 次方的量級。實際數一下：

<!-- gen: table((["n", "答案", "遞迴呼叫次數"], [[n, climb3_list(n), call_count(climb3_recursive, n)] for n in (5, 10, 15)])) -->

| n | 答案 | 遞迴呼叫次數 |
|---|---|---|
| 5 | 13 | 46 |
| 10 | 274 | 979 |
| 15 | 5768 | 20617 |

<!-- /gen -->

n 每多 5，呼叫次數就變成 20 倍左右，n = 30 已經等不到結果，所以要改用迴圈。

</details>

### 10. 邊寫邊講的講稿

我先確認題目：這次每一步可以走一、二或三階，一樣問有幾種走法，順序不同算不同走法，n 至少是一，對嗎？

我先手算。一階一種，兩階兩種。三階有四種：一一一、一二、二一，還有直接跨三階。四階我列出來是七種。

規律的部分，跟只能走一、二階的版本一樣想最後一步，只是現在最後一步有三種可能，可能從 n 減一、n 減二或 n 減三階上來，所以 f(n) 等於這三項相加。四階的七種，剛好是三階的四種、兩階的兩種、一階的一種加起來。

這題我要特別小心終止條件。如果照抄上一題的小於等於二就回傳 n，算三階的時候會用到 f(0)，那樣會回傳零，少算了直接跨三階那一種。所以我把終止條件定成：剛好走到零階算一種，因為已經到頂了；走過頭變成負數算零種。這樣所有 n 都用同一條公式。

我先寫遞迴，n 等於零回傳一，n 小於零回傳零，其他就回傳三項相加。這個寫法每層分三支，是三的 n 次方，太慢了。

所以我改成迴圈。開一個長度 n 加一的陣列，零階設成一。然後 i 從一跑到 n，對每一種步數，如果 i 減步數大於等於零，就把那一格加進來。這裡一定要檢查不能是負數，因為 Python 的負索引不會報錯，會從尾巴倒著拿，結果錯了也看不出來。最後回傳最後一格。

我用四階走一遍：零階是一；一階只能從零階上來，是一；二階從一階和零階上來，是二；三階加三項，一加一加二是四；四階是一加二加四，等於七，跟手算一樣。

時間是 O(n)，因為每一階只看三個值；空間是 O(n)，如果要再省，可以只留最後三個數字，空間變成 O(1)。另外這個迴圈寫法有個好處，如果步數改成任何組合，只要把一二三換成參數就好。

---

## 3.3 爬樓梯變化：每階有成本，求最小成本【加分】

<!-- solution: ch03_03_min_cost_stairs -->

> 練習：[`practice/ch03_03_min_cost_stairs.py`](practice/ch03_03_min_cost_stairs.py) · 自我檢查：`python3 scripts/check.py ch03_03`

### 1. 題目

`cost[i]` 是踩上第 i 階要付的錢。可以從第 0 階或第 1 階開始，每次走 1 或 2 階，要走到**頂端**（最後一階再往上一步）。最少要付多少錢？（LeetCode 746）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `cost = [10, 15, 20]` | `15` | 從第 1 階開始，付 15，跨 2 階到頂端 |
| `cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]` | `6` | 避開所有 100 |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 頂端是最後一階，還是最後一階再上去？ | 差一格，答案就不同 | 最後一階再上去（位置 n） |
| 起點可以選第 0 或第 1 階嗎？起點要付錢嗎？ | LeetCode 的版本是可以選、踩上去就要付 | 可以選，踩上去才付 |
| 成本會有負數嗎？ | 有負數時「最小」的意義會變 | 都 >= 0 |

### 3. 小數字手算

用 `cost = [10, 15, 20]`，把所有路線列出來（數字是踩過的階）：

```python
def list_routes(cost, i, route):
    if i >= len(cost):
        print(route, "花費", sum(cost[j] for j in route))
        return
    list_routes(cost, i + 1, route + [i])
    if i + 1 < len(cost):
        list_routes(cost, i + 2, route + [i])

list_routes([10, 15, 20], 0, [])
list_routes([10, 15, 20], 1, [])
```

<!-- output -->
```text
[0, 1, 2] 花費 45
[0, 1] 花費 25
[0, 2] 花費 30
[1, 2] 花費 35
[1] 花費 15
```
<!-- /output -->

最便宜的是只踩第 1 階，花費 15。路線數量跟爬樓梯一樣是指數成長，所以不能一條一條試。

### 4. 規律與做法

跟爬樓梯一樣想最後一步，只是把「加總走法數」換成「取比較便宜的那條」：

- `best[i]` = 站到位置 i（還沒付 i 的錢）的最小花費。
- 起點可以選，所以 `best[0] = best[1] = 0`。
- 要站到位置 i，只可能從 i-1（付 `cost[i-1]`）或 i-2（付 `cost[i-2]`）上來：`best[i] = min(best[i-1] + cost[i-1], best[i-2] + cost[i-2])`。
- 答案是 `best[n]`，n 是頂端。

### 5. 程式

**解法一：list**

```python
def min_cost_list(cost):
    n = len(cost)
    best = [0] * (n + 1)
    for i in range(2, n + 1):
        best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])
    return best[n]
```

**解法二：只留最後兩個數字**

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

### 6. 逐行追蹤

`min_cost_list([10, 15, 20])`，只列出填 `best[i]` 的那一行：

<!-- gen: trace(min_cost_list([10, 15, 20]), show=["i", "best[i - 1] + cost[i - 1]", "best[i - 2] + cost[i - 2]", "best"], lines=["best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | best[i - 1] + cost[i - 1] | best[i - 2] + cost[i - 2] | best |
|---|---|---|---|---|---|---|---|
| 1 | 5 | `best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])` |  | 2 | 15 | 10 | [0, 0, 10, 0] |
| 2 | 5 | `best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])` |  | 3 | 30 | 15 | [0, 0, 10, 15] |

<!-- /gen -->

i = 3（頂端）時，從第 2 階上來要 10 + 20 = 30，從第 1 階上來要 0 + 15 = 15，取 15。

### 7. 複雜度

時間 O(n)，list 版空間 O(n)、兩個變數版 O(1)。

**一句話怎麼講**：「每個位置只看前兩個位置，時間 O(n)；只留兩個數字的話空間 O(1)。」

### 8. 常見錯誤

**錯誤：把頂端當成最後一階**

```python
def min_cost_wrong_top(cost):
    n = len(cost)
    best = [0] * (n + 1)
    for i in range(2, n + 1):
        best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])
    return best[n - 1]

print(min_cost_wrong_top([10, 15, 20]), min_cost_list([10, 15, 20]))
```

<!-- output -->
```text
10 15
```
<!-- /output -->

`best[n - 1]` 是「站上最後一階、還沒付它的錢」的花費，不是走到頂端。這種錯都是因為一開始沒問清楚頂端在哪。

### 9. 追問與變化題

**追問：如果要知道走了哪幾階？**

<details>
<summary>答案</summary>

用 list 版，從 `best[n]` 倒著找每一步是從哪裡來的：

```python
def min_cost_route(cost):
    n = len(cost)
    best = [0] * (n + 1)
    for i in range(2, n + 1):
        best[i] = min(best[i - 1] + cost[i - 1], best[i - 2] + cost[i - 2])
    route = []
    i = n
    while i >= 2:
        if best[i] == best[i - 1] + cost[i - 1]:
            i -= 1
        else:
            i -= 2
        route.append(i)
    return best[n], route[::-1]

print(min_cost_route([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]))
```

<!-- output -->
```text
(6, [0, 2, 4, 6, 7, 9])
```
<!-- /output -->

</details>

### 10. 開場三句

這題跟爬樓梯一樣想最後一步，只是把走法數相加換成取比較便宜的那一條。我先確認頂端是最後一階再往上一步、起點可以選第零或第一階，而且踩上去才要付錢，對嗎？我會用 best i 代表站到位置 i 的最小花費，它等於從 i 減一上來和從 i 減二上來兩者取小的。

---

## 3.4 費氏數列【必考】

<!-- solution: ch03_04_fibonacci -->

> 練習：[`practice/ch03_04_fibonacci.py`](practice/ch03_04_fibonacci.py) · 自我檢查：`python3 scripts/check.py ch03_04`

### 1. 題目

回傳第 n 個費氏數：F(0) = 0、F(1) = 1，之後每一項是前兩項的和。

| 輸入 | 輸出 |
|---|---|
| `n = 0` | `0` |
| `n = 1` | `1` |
| `n = 6` | `8` |
| `n = 10` | `55` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 從 F(0) = 0 開始，還是 F(1) = 1、F(2) = 1 開始？ | 有些題目從 1 開始編號，整個數列會差一格 | F(0) = 0、F(1) = 1 |
| 回傳第 n 個，還是印出前 n 個？ | 輸出格式不同 | 回傳第 n 個 |
| n 最大多少？ | 決定能不能用遞迴 | n 可能很大，用迴圈 |

### 3. 小數字手算

<!-- gen: table((["n", "F(n)", "怎麼來"], [[n, fib_loop(n), "定義" if n < 2 else f"{fib_loop(n - 2)} + {fib_loop(n - 1)}"] for n in range(9)])) -->

| n | F(n) | 怎麼來 |
|---|---|---|
| 0 | 0 | 定義 |
| 1 | 1 | 定義 |
| 2 | 1 | 0 + 1 |
| 3 | 2 | 1 + 1 |
| 4 | 3 | 1 + 2 |
| 5 | 5 | 2 + 3 |
| 6 | 8 | 3 + 5 |
| 7 | 13 | 5 + 8 |
| 8 | 21 | 8 + 13 |

<!-- /gen -->

### 4. 規律與做法

題目已經給了遞推式 F(n) = F(n-1) + F(n-2)，終止條件是 F(0) = 0、F(1) = 1。

- 照定義寫遞迴：最直覺，但跟爬樓梯一樣會重複計算。
- 從小算到大：只需要前兩項，所以用兩個變數 `a`、`b`，每一圈往前推一格。

這題和爬樓梯是同一個數列：爬樓梯是 1、2、3、5、8，費氏是 0、1、1、2、3、5、8，**爬樓梯的 f(n) = F(n+1)**。

### 5. 程式

**解法一：照定義寫遞迴**

```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)
```

**解法二：迴圈，只留最後兩個數字**

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

- 開始時 `a` 是 F(0)、`b` 是 F(1)。
- 每跑一圈往前推一格；跑 n 圈之後，`a` 是 F(n)。
- 迴圈變數用不到，所以寫 `_`。

遞迴的呼叫次數：

<!-- gen: table((["n", "F(n)", "fib_recursive 呼叫次數"], [[n, fib_loop(n), call_count(fib_recursive, n)] for n in (5, 10, 15, 20)])) -->

| n | F(n) | fib_recursive 呼叫次數 |
|---|---|---|
| 5 | 5 | 15 |
| 10 | 55 | 177 |
| 15 | 610 | 1973 |
| 20 | 6765 | 21891 |

<!-- /gen -->

### 6. 逐行追蹤

`fib_loop(6)`：

<!-- gen: trace(fib_loop(6), show=["a", "b"]) -->

| 步驟 | 行 | 這一行 | 結果 | a | b |
|---|---|---|---|---|---|
| 1 | 2 | `a, b = 0, 1` |  | 0 | 1 |
| 2 | 3 | `for _ in range(n):` |  | 0 | 1 |
| 3 | 4 | `a, b = b, a + b` |  | 1 | 1 |
| 4 | 3 | `for _ in range(n):` |  | 1 | 1 |
| 5 | 4 | `a, b = b, a + b` |  | 1 | 2 |
| 6 | 3 | `for _ in range(n):` |  | 1 | 2 |
| 7 | 4 | `a, b = b, a + b` |  | 2 | 3 |
| 8 | 3 | `for _ in range(n):` |  | 2 | 3 |
| 9 | 4 | `a, b = b, a + b` |  | 3 | 5 |
| 10 | 3 | `for _ in range(n):` |  | 3 | 5 |
| 11 | 4 | `a, b = b, a + b` |  | 5 | 8 |
| 12 | 3 | `for _ in range(n):` |  | 5 | 8 |
| 13 | 4 | `a, b = b, a + b` |  | 8 | 13 |
| 14 | 3 | `for _ in range(n):` | 迴圈結束 | 8 | 13 |
| 15 | 5 | `return a` | 8 | 8 | 13 |

<!-- /gen -->

`a` 依序是 0、1、1、2、3、5、8，跑完 6 圈停在 F(6) = 8。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 遞迴 | O(2^n) | O(n) |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「照定義遞迴會重複算，是指數時間；改成迴圈只留前兩項，時間 O(n)、空間 O(1)。」

### 8. 常見錯誤

**錯誤 1：回傳 `b` 而不是 `a`**

```python
def fib_return_b(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return b

print([fib_return_b(n) for n in range(7)])
print([fib_loop(n) for n in range(7)])
```

<!-- output -->
```text
[1, 1, 2, 3, 5, 8, 13]
[0, 1, 1, 2, 3, 5, 8]
```
<!-- /output -->

整個數列往前錯了一格。寫完拿 n = 0、1 代進去檢查最快：F(0) 應該是 0。

**錯誤 2：終止條件只寫 `n == 0`**

<!-- verify: error RecursionError -->

```python
def fib_wrong_base(n):
    if n == 0:
        return 0
    return fib_wrong_base(n - 1) + fib_wrong_base(n - 2)

print(fib_wrong_base(2))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

`fib_wrong_base(1)` 會去算 `fib_wrong_base(-1)`，從此一路往負數走，停不下來。

### 9. 追問與變化題

**追問 1：遞迴版可以不改成迴圈，但變快嗎？**

<details>
<summary>答案</summary>

加記憶化。Python 內建 `functools.cache`，掛在函式上就會自動把算過的結果存起來：

```python
from functools import cache

@cache
def fib_cached(n):
    if n <= 1:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)

print(fib_cached(50))
```

<!-- output -->
```text
12586269025
```
<!-- /output -->

時間變 O(n)，但遞迴深度一樣是 n，n 太大還是會超過遞迴深度上限。面試時先問能不能用內建工具；不行就自己用 dict 存（見 3.1 解法二）。

</details>

**追問 2：印出前 n 個費氏數？**

<details>
<summary>答案</summary>

```python
def fib_first(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

print(fib_first(10))
print(fib_first(0))
```

<!-- output -->
```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[]
```
<!-- /output -->

</details>

### 10. 邊寫邊講的講稿

我先確認一下，費氏數列是從 F 零等於零、F 一等於一開始，之後每一項是前兩項的和，要回傳第 n 項，對嗎？n 會不會很大？

我先列幾項：零、一、一、二、三、五、八，所以 F 六是八。

題目已經給了公式，最直覺的寫法是照定義遞迴：n 小於等於一就回傳 n，不然回傳 n 減一和 n 減二兩項相加。不過這樣會重複計算，跟爬樓梯一樣，呼叫次數是指數成長。

所以我改成迴圈，只留兩個變數。a 一開始是 F 零，也就是零，b 是 F 一，也就是一。然後跑 n 圈，每一圈把 a、b 同時更新成 b 和 a 加 b。跑完 n 圈之後，a 就是 F n，回傳 a。這裡要注意回傳的是 a 不是 b，回傳 b 會整個錯一格。

我用 n 等於六驗算一次。a 會依序變成一、一、二、三、五、八，跑完六圈 a 是八，對。再檢查邊界，n 等於零的時候迴圈一次都不跑，直接回傳零，也對。

時間複雜度是 O(n)，空間是 O(1)。如果面試官希望保留遞迴，我可以加記憶化，時間一樣是 O(n)，但 n 太大會碰到遞迴深度上限。

---

## 3.5 階乘【必考】

<!-- solution: ch00_02_factorial -->

> 這題的程式和[第 0 章](00-basics.md)用來示範遞迴的是同一份。練習：[`practice/ch00_02_factorial.py`](practice/ch00_02_factorial.py) · 自我檢查：`python3 scripts/check.py ch00_02`

### 1. 題目

回傳 n! = 1 × 2 × … × n，規定 0! = 1。

| 輸入 | 輸出 |
|---|---|
| `n = 4` | `24` |
| `n = 1` | `1` |
| `n = 0` | `1` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 0! 要回傳多少？ | 很多人寫成 0 | 0! = 1（數學定義） |
| 會給負數嗎？ | 負數沒有階乘，要決定回傳什麼或丟錯誤 | n >= 0 |
| n 最大多少？ | 遞迴版深度是 n | 不大；很大時用迴圈 |

### 3. 小數字手算

<!-- gen: table((["n", "n!", "怎麼來"], [[n, factorial_loop(n), "定義" if n == 0 else f"{n} × {factorial_loop(n - 1)}"] for n in range(6)])) -->

| n | n! | 怎麼來 |
|---|---|---|
| 0 | 1 | 定義 |
| 1 | 1 | 1 × 1 |
| 2 | 2 | 2 × 1 |
| 3 | 6 | 3 × 2 |
| 4 | 24 | 4 × 6 |
| 5 | 120 | 5 × 24 |

<!-- /gen -->

每一個都是「n 乘上前一個」：n! = n × (n-1)!。

### 4. 規律與做法

- **遞迴**：n! = n × (n-1)!，終止條件是 n <= 1 時回傳 1（同時處理了 0 和 1）。
- **迴圈**：`result` 從 1 開始，乘上 2、3、…、n。

這題的遞迴**不會重複計算**：每一層只呼叫自己一次，是一條直線，不是樹。所以遞迴版和迴圈版時間一樣是 O(n)，差在遞迴要 O(n) 的呼叫堆疊空間。

### 5. 程式

**寫法一：遞迴**

```python
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)
```

呼叫是一條直線，沒有重複：

<!-- gen: calls(factorial_recursive(4)) -->

```text
factorial_recursive(4) → 24
└── factorial_recursive(3) → 6
    └── factorial_recursive(2) → 2
        └── factorial_recursive(1) → 1

共呼叫 4 次
```

<!-- /gen -->

**寫法二：迴圈**

```python
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

`range(2, n + 1)`：乘 1 沒有意義，所以從 2 開始；n = 0 或 1 時迴圈一次都不跑，直接回傳 1。

### 6. 逐行追蹤

`factorial_loop(5)`：

<!-- gen: trace(factorial_loop(5), show=["i", "result"]) -->

| 步驟 | 行 | 這一行 | 結果 | i | result |
|---|---|---|---|---|---|
| 1 | 2 | `result = 1` |  |  | 1 |
| 2 | 3 | `for i in range(2, n + 1):` |  | 2 | 1 |
| 3 | 4 | `result *= i` |  | 2 | 2 |
| 4 | 3 | `for i in range(2, n + 1):` |  | 3 | 2 |
| 5 | 4 | `result *= i` |  | 3 | 6 |
| 6 | 3 | `for i in range(2, n + 1):` |  | 4 | 6 |
| 7 | 4 | `result *= i` |  | 4 | 24 |
| 8 | 3 | `for i in range(2, n + 1):` |  | 5 | 24 |
| 9 | 4 | `result *= i` |  | 5 | 120 |
| 10 | 3 | `for i in range(2, n + 1):` | 迴圈結束 | 5 | 120 |
| 11 | 5 | `return result` | 120 | 5 | 120 |

<!-- /gen -->

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 遞迴 | O(n) | O(n)（呼叫堆疊） |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「乘 n 次，時間 O(n)；遞迴版要 n 層呼叫堆疊，所以空間 O(n)，迴圈版是 O(1)。」

### 8. 常見錯誤

**錯誤 1：`result` 從 0 開始**

```python
def factorial_start_zero(n):
    result = 0
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial_start_zero(5), factorial_loop(5))
```

<!-- output -->
```text
0 120
```
<!-- /output -->

乘法的起點是 1，加法的起點才是 0。

**錯誤 2：`range(1, n)` 少乘了 n**

```python
def factorial_off_by_one(n):
    result = 1
    for i in range(1, n):
        result *= i
    return result

print(factorial_off_by_one(5), factorial_loop(5))
```

<!-- output -->
```text
24 120
```
<!-- /output -->

算出來的是 4!。

**錯誤 3：沒有終止條件**

<!-- verify: error RecursionError -->

```python
def factorial_no_base(n):
    return n * factorial_no_base(n - 1)

print(factorial_no_base(3))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

### 9. 追問與變化題

**追問 1：n 很大時遞迴版會怎樣？**

<details>
<summary>答案</summary>

遞迴深度是 n，超過 Python 預設的上限 1000 就會報錯。迴圈版沒問題：

<!-- verify: error RecursionError -->

```python
print(factorial_recursive(1500))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

```python
print(len(str(factorial_loop(1500))), "位數")
```

<!-- output -->
```text
4115 位數
```
<!-- /output -->

可以用 `sys.setrecursionlimit` 調高上限，但治標不治本，面試時說「改成迴圈」比較好。

</details>

**追問 2：負數要怎麼處理？**

<details>
<summary>答案</summary>

負數沒有階乘，比較好的做法是丟出錯誤，讓呼叫的人知道輸入不合法。內建的 `math.factorial` 就是這樣：

<!-- verify: error ValueError -->

```python
import math

print(math.factorial(5))
print(math.factorial(-1))
```

<!-- output -->
```text
120
ValueError: factorial() not defined for negative values
```
<!-- /output -->

自己寫的話，在最前面加 `if n < 0: raise ValueError("n must be >= 0")`。

</details>

### 10. 邊寫邊講的講稿

我先確認題目：回傳 n 的階乘，零的階乘是一，n 不會是負數，對嗎？如果可能給負數，我會丟出錯誤。

先手算：一的階乘是一，二是二，三是六，四是二十四，五是一百二十。每一個都是 n 乘上前一個的階乘。

所以遞迴的寫法是：n 小於等於一的時候回傳一，這同時處理了零和一兩種情況；不然就回傳 n 乘上 n 減一的階乘。這題的遞迴每一層只呼叫自己一次，是一條直線，不會像費氏數列那樣重複計算。

不過遞迴要 n 層呼叫堆疊，n 很大會超過 Python 的遞迴深度上限，所以我也寫迴圈版。result 從一開始，注意不是零，因為是乘法。然後 i 從二跑到 n，每一圈乘上 i，最後回傳 result。range 要寫到 n 加一，才會乘到 n。

我用五驗算：result 依序是二、六、二十四、一百二十，回傳一百二十。n 等於零或一的時候，迴圈不會跑，直接回傳一，也是對的。

時間複雜度兩種都是 O(n)；空間的話，遞迴是 O(n)，迴圈是 O(1)。

---

## 3.6 次方【必考】

<!-- solution: ch03_06_power -->

> 練習：[`practice/ch03_06_power.py`](practice/ch03_06_power.py) · 自我檢查：`python3 scripts/check.py ch03_06`

### 1. 題目

不用 `**` 和 `pow()`，回傳 `base` 的 `exp` 次方。

| 輸入 | 輸出 |
|---|---|
| `base = 2, exp = 10` | `1024` |
| `base = 3, exp = 0` | `1` |
| `base = -2, exp = 3` | `-8` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `**` 嗎？ | 可以的話一行就好，題目就沒意義了，通常是不行 | 不行 |
| `exp` 會是負數嗎？小數呢？ | 負次方要變成倒數，回傳 float | `exp` 是 >= 0 的整數 |
| `exp` 會很大嗎？ | 很大時要用快速冪 | 可能很大 |

### 3. 小數字手算

**直覺做法**：2 的 10 次方就是 2 乘 10 次。

**更快的做法**：次方可以對半拆。

- 2^10 = 2^5 × 2^5（偶數：拆成兩半相乘）
- 2^5 = 2^2 × 2^2 × 2（奇數：拆成兩半，再多乘一個 2）
- 2^2 = 2^1 × 2^1
- 2^1 = 2^0 × 2^0 × 2
- 2^0 = 1

每拆一次次方就減半，所以只要拆幾次就到底。每一半只要算一次，再自己乘自己：

<!-- gen: calls(power_fast(2, 10)) -->

```text
power_fast(2, 10) → 1024
└── power_fast(2, 5) → 32
    └── power_fast(2, 2) → 4
        └── power_fast(2, 1) → 2
            └── power_fast(2, 0) → 1

共呼叫 5 次
```

<!-- /gen -->

### 4. 規律與做法

- **迴圈**：`result` 從 1 開始，乘 `exp` 次 `base`。
- **快速冪**：先算一半 `half = base^(exp // 2)`，偶數回傳 `half * half`，奇數再多乘一個 `base`。終止條件是 `exp == 0` 回傳 1。

關鍵是 `half` 只算一次、存起來用兩次。如果寫成「呼叫兩次自己再相乘」，就退回 O(n) 了（見常見錯誤 1）。

### 5. 程式

**用內建**（面試官沒禁止時）

```python
def power_builtin(base, exp):
    return base ** exp
```

**解法一：迴圈乘 exp 次**

```python
def power_loop(base, exp):
    result = 1
    for _ in range(exp):
        result *= base
    return result
```

**解法二：快速冪**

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

### 6. 逐行追蹤

`power_loop(3, 4)`：

<!-- gen: trace(power_loop(3, 4), show=["result"]) -->

| 步驟 | 行 | 這一行 | 結果 | result |
|---|---|---|---|---|
| 1 | 2 | `result = 1` |  | 1 |
| 2 | 3 | `for _ in range(exp):` |  | 1 |
| 3 | 4 | `result *= base` |  | 3 |
| 4 | 3 | `for _ in range(exp):` |  | 3 |
| 5 | 4 | `result *= base` |  | 9 |
| 6 | 3 | `for _ in range(exp):` |  | 9 |
| 7 | 4 | `result *= base` |  | 27 |
| 8 | 3 | `for _ in range(exp):` |  | 27 |
| 9 | 4 | `result *= base` |  | 81 |
| 10 | 3 | `for _ in range(exp):` | 迴圈結束 | 81 |
| 11 | 5 | `return result` | 81 | 81 |

<!-- /gen -->

`power_fast` 是遞迴，看第 3 部分的呼叫樹：從 `exp = 10` 一路減半到 0，再一層一層往回乘。

### 7. 複雜度

| 寫法 | 時間 | 空間 |
|---|---|---|
| 迴圈 | O(exp) | O(1) |
| 快速冪 | O(log exp)（每次減半） | O(log exp)（遞迴深度） |

**一句話怎麼講**：「迴圈要乘 exp 次，是 O(n)；快速冪每次把次方砍一半，只要 log n 層，是 O(log n)。」

### 8. 常見錯誤

**錯誤 1：一半算了兩次**

```python
calls = 0

def power_twice(base, exp):
    global calls
    calls += 1
    if exp == 0:
        return 1
    if exp % 2 == 0:
        return power_twice(base, exp // 2) * power_twice(base, exp // 2)
    return power_twice(base, exp // 2) * power_twice(base, exp // 2) * base

print(power_twice(2, 10), "呼叫", calls, "次")
```

<!-- output -->
```text
1024 呼叫 31 次
```
<!-- /output -->

答案對，但同一個一半算兩次，呼叫樹每層分兩支，總共的工作量又回到 O(n)。正確版本（`half` 只算一次）的呼叫次數：

<!-- gen: table((["寫法", "power(2, 10) 呼叫次數"], [["power_fast（half 算一次）", call_count(power_fast, 2, 10)]])) -->

| 寫法 | power(2, 10) 呼叫次數 |
|---|---|
| power_fast（half 算一次） | 5 |

<!-- /gen -->

**錯誤 2：用 `/` 而不是 `//`**

<!-- verify: error RecursionError -->

```python
def power_float_div(base, exp):
    if exp == 0:
        return 1
    half = power_float_div(base, exp / 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base

print(power_float_div(2, 10))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

`exp / 2` 會得到小數（10 → 5.0 → 2.5 → 1.25 …），永遠不會剛好等於 0，遞迴停不下來。整數除法要用 `//`。

**錯誤 3：奇數忘了多乘一個 `base`**

```python
def power_forget_odd(base, exp):
    if exp == 0:
        return 1
    half = power_forget_odd(base, exp // 2)
    return half * half

print(power_forget_odd(2, 10), power_fast(2, 10))
```

<!-- output -->
```text
1 1024
```
<!-- /output -->

`exp // 2` 會把奇數的那個 1 丟掉，要補回來。

### 9. 追問與變化題

**追問 1：`exp` 是負數怎麼辦？**

<details>
<summary>答案</summary>

`base` 的負 n 次方 = 1 / `base` 的 n 次方。先算正的，再取倒數；`base` 是 0 時沒有意義，要先擋掉：

```python
def power_signed(base, exp):
    if exp < 0:
        return 1 / power_fast(base, -exp)
    return power_fast(base, exp)

print(power_signed(2, -3), power_signed(2, 3))
```

<!-- output -->
```text
0.125 8
```
<!-- /output -->

</details>

**追問 2：快速冪可以不用遞迴嗎？**

<details>
<summary>答案</summary>

可以，看 `exp` 的二進位：每一輪 `base` 自乘一次（變成 base^1、base^2、base^4…），`exp` 的最低位是 1 就把目前的 `base` 乘進答案。

```python
def power_fast_loop(base, exp):
    result = 1
    while exp > 0:
        if exp % 2 == 1:
            result *= base
        base *= base
        exp //= 2
    return result

print(power_fast_loop(2, 10), power_fast_loop(3, 5), power_fast_loop(5, 0))
```

<!-- output -->
```text
1024 243 1
```
<!-- /output -->

時間一樣 O(log n)，空間 O(1)。

</details>

### 10. 邊寫邊講的講稿

我先確認題目：不能用兩個星號或 pow，exp 是大於等於零的整數，對嗎？如果可能是負數，我等一下再處理。

最直覺的做法是迴圈：result 從一開始，乘 exp 次 base。像二的十次方就乘十次二，得到一千零二十四。這是 O(n)。

如果 exp 很大，可以更快。我注意到次方可以對半拆：二的十次方等於二的五次方乘二的五次方；二的五次方是奇數，等於二的二次方乘二的二次方再多乘一個二。每拆一次，次方就減半。

所以我寫一個遞迴：exp 等於零的時候回傳一，這是終止條件。不然先算 half，等於 base 的 exp 整除二次方。如果 exp 是偶數就回傳 half 乘 half，奇數就再多乘一個 base。這裡有兩個地方要小心，第一，half 只算一次存起來，不要呼叫兩次自己，不然又變回 O(n)；第二，要用整數除法，用一般除法會變成小數，永遠到不了零。

我用二的十次方走一遍：十拆成五，五拆成二，二拆成一，一拆成零。零回傳一；一是奇數，一乘一乘二是二；二是偶數，二乘二是四；五是奇數，四乘四乘二是三十二；十是偶數，三十二乘三十二是一千零二十四，對。

複雜度的部分，迴圈版是 O(n)；快速冪每次把次方砍一半，只要 log n 層，所以時間是 O(log n)，空間是遞迴深度，也是 O(log n)。

---

## 3.7 數字各位數加總【必考】

<!-- solution: ch03_07_digit_sum -->

> 練習：[`practice/ch03_07_digit_sum.py`](practice/ch03_07_digit_sum.py) · 自我檢查：`python3 scripts/check.py ch03_07`

### 1. 題目

回傳整數 n 每一位數字的和，負數忽略負號。

| 輸入 | 輸出 |
|---|---|
| `n = 1234` | `10` |
| `n = 0` | `0` |
| `n = -507` | `12` |

### 2. 開口先確認

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以轉成字串嗎？ | 轉字串最簡單，面試官常要你用數學做 | 兩種都寫 |
| 會給負數嗎？ | 負數用 `%`、`//` 會出現意外的結果（見常見錯誤 1） | 會，忽略負號 |
| 輸入是 int 還是字串？ | 字串的話直接走訪每個字元 | int |

### 3. 小數字手算

用 1234 手算：每次拿出個位數，再把個位數去掉。

<!-- gen: table((["n", "n % 10（個位數）", "n // 10（去掉個位數）"], [[k, k % 10, k // 10] for k in (1234, 123, 12, 1)])) -->

| n | n % 10（個位數） | n // 10（去掉個位數） |
|---|---|---|
| 1234 | 4 | 123 |
| 123 | 3 | 12 |
| 12 | 2 | 1 |
| 1 | 1 | 0 |

<!-- /gen -->

個位數依序是 4、3、2、1，加起來是 10。n 變成 0 時就沒有數字了，停下來。

### 4. 規律與做法

- `n % 10` 拿到個位數，`n // 10` 去掉個位數。
- 重複到 `n` 變成 0。
- 負數先用 `abs()` 轉正。
- 遞迴版：一個數的各位數和 = 個位數 + 「去掉個位數之後」的各位數和；終止條件是只剩一位數（`n < 10`）。

### 5. 程式

**用內建：轉成字串**

```python
def digit_sum_str(n):
    return sum(int(d) for d in str(abs(n)))
```

**解法一：迴圈**

```python
def digit_sum_loop(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total
```

**解法二：遞迴**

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

### 6. 逐行追蹤

`digit_sum_loop(1234)`：

<!-- gen: trace(digit_sum_loop(1234), show=["n", "total"]) -->

| 步驟 | 行 | 這一行 | 結果 | n | total |
|---|---|---|---|---|---|
| 1 | 2 | `n = abs(n)` |  | 1234 |  |
| 2 | 3 | `total = 0` |  | 1234 | 0 |
| 3 | 4 | `while n > 0:` | True | 1234 | 0 |
| 4 | 5 | `total += n % 10` |  | 1234 | 4 |
| 5 | 6 | `n //= 10` |  | 123 | 4 |
| 6 | 4 | `while n > 0:` | True | 123 | 4 |
| 7 | 5 | `total += n % 10` |  | 123 | 7 |
| 8 | 6 | `n //= 10` |  | 12 | 7 |
| 9 | 4 | `while n > 0:` | True | 12 | 7 |
| 10 | 5 | `total += n % 10` |  | 12 | 9 |
| 11 | 6 | `n //= 10` |  | 1 | 9 |
| 12 | 4 | `while n > 0:` | True | 1 | 9 |
| 13 | 5 | `total += n % 10` |  | 1 | 10 |
| 14 | 6 | `n //= 10` |  | 0 | 10 |
| 15 | 4 | `while n > 0:` | False | 0 | 10 |
| 16 | 7 | `return total` | 10 | 0 | 10 |

<!-- /gen -->

### 7. 複雜度

時間 O(位數) = O(log n)（以 10 為底），因為每一圈 n 除以 10；迴圈版空間 O(1)，遞迴版 O(位數)。

**一句話怎麼講**：「每一圈去掉一位數，跑的次數是位數，也就是 O(log n)；空間 O(1)。」

### 8. 常見錯誤

**錯誤 1：負數沒有先取絕對值**

Python 的 `%` 和 `//` 遇到負數，結果跟直覺不一樣：

```python
print(-507 % 10, -507 // 10)
print(-1 % 10, -1 // 10)
```

<!-- output -->
```text
3 -51
9 -1
```
<!-- /output -->

`//` 是**往負無窮取整**，所以 -1 // 10 是 -1，永遠不會變成 0。如果迴圈條件寫成 `while n != 0`，負數會變成無窮迴圈：

<!-- verify: skip 無窮迴圈：-1 // 10 永遠是 -1 -->

```python
def digit_sum_no_abs(n):
    total = 0
    while n != 0:
        total += n % 10
        n //= 10
    return total

print(digit_sum_no_abs(-507))
```

寫成 `while n > 0` 不會無窮迴圈，但負數會直接回傳 0。兩種都要先 `abs()`。

**錯誤 2：字串版沒有處理負號**

<!-- verify: error ValueError -->

```python
def digit_sum_str_no_abs(n):
    return sum(int(d) for d in str(n))

print(digit_sum_str_no_abs(-507))
```

<!-- output -->
```text
ValueError: invalid literal for int() with base 10: '-'
```
<!-- /output -->

`str(-507)` 是 `"-507"`，第一個字元 `"-"` 不能轉成數字。

### 9. 追問與變化題

**追問 1：一直加到剩一位數為止？**（例如 38 → 3 + 8 = 11 → 1 + 1 = 2）

<details>
<summary>答案</summary>

外面再包一層迴圈，結果還是兩位數以上就繼續加：

```python
def digital_root(n):
    n = abs(n)
    while n >= 10:
        n = digit_sum_loop(n)
    return n

print(digital_root(38), digital_root(9875), digital_root(0))
```

<!-- output -->
```text
2 2 0
```
<!-- /output -->

數學上有 O(1) 的公式（n 不是 0 時答案是 `1 + (n - 1) % 9`），面試時知道有這回事就好。

</details>

**追問 2：反過來，把各位數倒過來排（1234 → 4321）？**

<details>
<summary>答案</summary>

同樣用 `% 10` 拿個位數，但不是加起來，而是「答案乘 10 再加上個位數」，見[第 4 章的反轉整數](04-numbers.md)。

</details>

### 10. 邊寫邊講的講稿

我先確認題目：給一個整數，回傳每一位數字的和，負數的話忽略負號。我可以把數字轉成字串嗎，還是要用數學的方式做？

如果可以轉字串，最簡單的做法是取絕對值之後轉成字串，每個字元轉回整數再加總。不過我猜您想看數學的做法，所以我兩個都寫。

數學的做法是：除以十的餘數就是個位數，整數除以十就是把個位數去掉。我用一二三四手算：餘數是四，剩一二三；餘數是三，剩十二；餘數是二，剩一；餘數是一，剩零就停。四加三加二加一是十。

寫成程式，先把 n 取絕對值。這一步很重要，因為 Python 的整數除法是往負無窮取整，負一整除十還是負一，如果迴圈條件是不等於零就會變成無窮迴圈。接著 total 從零開始，當 n 大於零的時候，total 加上 n 除以十的餘數，n 再整除十。最後回傳 total。

我用一二三四走一遍：total 依序變成四、七、九、十，n 依序變成一二三、十二、一、零，迴圈結束，回傳十。再檢查邊界，n 是零的時候迴圈不跑，回傳零，對；負五零七取絕對值之後是五零七，答案十二。

時間複雜度是位數的數量，也就是 O(log n)，空間是 O(1)。也可以寫成遞迴：個位數加上去掉個位數之後的答案，只剩一位數的時候直接回傳。
