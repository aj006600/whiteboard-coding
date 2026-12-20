# 第 2 章 遞推與遞迴【必考】

> **一句話重點**：這章的題目都是「第 n 個答案可以用前面幾個算出來」。先手算 f(1)、f(2)、f(3)，再想「最後一步」找遞推式（爬樓梯最後一步跨 1 或跨 2，所以 f(n) = f(n-1) + f(n-2)），定好終止條件，最後一路改寫法：遞迴 → 記憶化 → 迴圈 → 只留幾個變數，時間從 O(2^n) 降到 O(n)。2.8–2.11 是同一套步驟用在動態規劃（DP）：打家劫舍、零錢兌換、走格子都是「想最後一步、把算過的存起來」。

| # | 題目 | 優先級 | 一句話 |
|---|---|---|---|
| 2.1 | [爬樓梯](#21-爬樓梯必考) | 【必考】 | 最後一步跨 1 或跨 2，f(n) = f(n-1) + f(n-2)；兩個變數 O(n) 時間、O(1) 空間 |
| 2.2 | [一次可以走 1、2、3 階](#22-爬樓梯變化一次可以走-123-階必考) | 【必考】 | 多加一項 f(n-3)；終止條件改成「剛好走到 0 算 1 種，走過頭算 0 種」 |
| 2.3 | [每階有成本，求最小成本](#23-爬樓梯變化每階有成本求最小成本加分) | 【加分】 | 加總換成取 min：best(i) = min(從 i-1 上來, 從 i-2 上來) |
| 2.4 | [費氏數列](#24-費氏數列必考) | 【必考】 | 爬樓梯的原型；爬樓梯的 f(n) 就是費氏的 F(n+1) |
| 2.5 | [階乘](#25-階乘必考) | 【必考】 | n! = n × (n-1)!，0! = 1；遞迴只有一條鏈，不會重複計算 |
| 2.6 | [次方](#26-次方必考) | 【必考】 | 迴圈乘 exp 次是 O(n)；次方減半（快速冪）是 O(log n) |
| 2.7 | [數字各位數加總](#27-數字各位數加總必考) | 【必考】 | `% 10` 拿個位數、`// 10` 去掉個位數；負數先取絕對值 |
| 2.8 | [打家劫舍](#28-打家劫舍常考) | 【常考】 | 最後一間偷或不偷：best(k) = max(best(k-1), best(k-2) + nums[k-1])；跟爬樓梯一樣改到兩個變數 |
| 2.9 | [零錢兌換](#29-零錢兌換常考) | 【常考】 | 最後一枚試每種面額：dp[a] = min(dp[a - c] + 1)；起點用無限大，湊不出來回傳 -1；先拿最大的不一定對 |
| 2.10 | [走格子](#210-走格子常考) | 【常考】 | 最後一步從上面或左邊來：每格 = 上面 + 左邊；第一列、第一欄都是 1，只留一列就夠 |
| 2.11 | [最長遞增子序列](#211-最長遞增子序列加分) | 【加分】 | dp[i] = 以 nums[i] 結尾的最長長度，答案取 max(dp)；子序列不用連續；tails + 二分搜尋是 O(n log n) |

---

## 2.1 爬樓梯【必考】

<!-- solution: ch02_01_climb_stairs -->

> 練習：[`practice/ch02_01_climb_stairs.py`](practice/ch02_01_climb_stairs.py) · 自我檢查：`python3 scripts/check.py ch02_01`

### 題目

有 n 階樓梯，每次可以走 1 階或 2 階，走到頂端共有幾種不同的走法？

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `n = 1` | `1` | 1 |
| `n = 2` | `2` | 1+1、2 |
| `n = 3` | `3` | 1+1+1、1+2、2+1 |
| `n = 5` | `8` | |

### 解法

**解法一：遞迴**（最直覺，照公式寫）

```python
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)
```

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

<details>
<summary>容易看錯的地方</summary>

- **順序不同就算不同走法**：1+2 和 2+1 是兩種。當成「組合」來數，答案會完全不一樣。
- 問的是**有幾種走法**，不是「最少走幾步」。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 最小是多少？會給 0 嗎？ | 決定終止條件怎麼寫 | n >= 1 |
| n 最大到多少？ | n 很大時，純遞迴會慢到跑不完，記憶化遞迴會超過 Python 的遞迴深度上限 | n <= 45（LeetCode 的範圍） |
| 一次只能走 1 或 2 階嗎？ | 變化題最常改這裡（見 [2.2](#22-爬樓梯變化一次可以走-123-階必考)） | 只有 1、2 |
| 回傳數量就好，還是要列出每一種走法？ | 列出走法是另一題，複雜度完全不同 | 只要數量 |

</details>

<details>
<summary>規律與做法</summary>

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

**解法一：遞迴**（最直覺，照公式寫）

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

- list 開 `n + 1` 格，讓 `ways[i]` 剛好對應第 i 階，`ways[0]` 用不到。
- `range(3, n + 1)` 才會跑到 n（含頭不含尾）。

**解法四：只用兩個變數**（面試的最終版）

- 進迴圈前：`a` 是 f(1)、`b` 是 f(2)。
- 每一圈結束後：`a` 是 f(i-1)、`b` 是 f(i)。
- `a, b = b, a + b` 會**先算完右邊**（舊的 `b` 和舊的 `a + b`），再同時指定給左邊，所以不會用到改到一半的值。

四種寫法的答案一樣：

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | O(2^n)（每層分兩支） | O(n)（遞迴最深 n 層） |
| 解法二：記憶化 | O(n)（每個 n 只算一次） | O(n)（dict + 遞迴深度） |
| 解法三：迴圈存 list | O(n) | O(n) |
| 解法四：兩個變數 | O(n) | O(1) |

**一句話怎麼講**：「純遞迴每次分兩支，而且會重複算，大約是 O(2 的 n 次方)；記憶化或迴圈讓每一階只算一次，是 O(n)；因為只需要前兩項，用兩個變數就把空間降到 O(1)。」

> 純遞迴精確一點是 O(1.618^n)（黃金比例），面試說「指數級，上限 O(2^n)」就夠了。

</details>

<details>
<summary>常見錯誤</summary>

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

答案沒錯，但呼叫次數是指數成長（見「規律與做法」裡的表），n = 45 時要好幾十億次，面試現場等不到結果。寫完遞迴一定要主動講「這會重複計算」，再改成迴圈。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：n = 45 時，純遞迴要呼叫幾次？**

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

n = 5 和 25 跟「規律與做法」裡實際數到的次數一樣；n = 45 要呼叫二十幾億次。

**追問 2：n = 5000 時，記憶化遞迴和迴圈版會怎樣？**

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

**追問 3：n = 0 要回傳什麼？**

題目通常保證 n >= 1，所以先問。這份解答會回傳 0（`if n <= 2: return n`）。如果面試官說「站在原地不動也算一種」，就回傳 1，這也是 2.2 的遞迴把 f(0) 定成 1 的原因。重點是**主動講出你的假設**。

**變化 1：一次可以走 1、2 或 3 階？**

最後一步多一種可能，遞推式多一項：f(n) = f(n-1) + f(n-2) + f(n-3)。完整解法見 [2.2](#22-爬樓梯變化一次可以走-123-階必考)。

**變化 2：有些階壞掉不能踩？**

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

**變化 3：要列出每一種走法，不只是數量？**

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

**變化 4：為什麼這題跟費氏數列一樣？**

遞推式一樣，只是起點不同。費氏是 0、1、1、2、3、5、8，爬樓梯是 1、2、3、5、8，所以爬樓梯的 f(n) 就是費氏的 F(n+1)。見 [2.4](#24-費氏數列必考)。

</details>

---

## 2.2 爬樓梯變化：一次可以走 1、2、3 階【必考】

<!-- solution: ch02_02_climb_stairs_123 -->

> 練習：[`practice/ch02_02_climb_stairs_123.py`](practice/ch02_02_climb_stairs_123.py) · 自我檢查：`python3 scripts/check.py ch02_02`

### 題目

有 n 階樓梯，每次可以走 1、2 或 3 階，走到頂端有幾種走法？

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `n = 1` | `1` | 1 |
| `n = 2` | `2` | 1+1、2 |
| `n = 3` | `4` | 1+1+1、1+2、2+1、3 |
| `n = 4` | `7` | |
| `n = 5` | `13` | |

### 解法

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

<details>
<summary>容易看錯的地方</summary>

- 照抄 2.1 的終止條件 `if n <= 2: return n` 會錯：f(3) 要用到 f(0)，而 f(0) 不是 0（見常見錯誤 1）。
- 一樣是順序不同算不同走法。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| n 最小是多少？ | 決定終止條件 | n >= 1 |
| 能走的步數會不會再變？例如 1、3、5？ | 如果會變，直接寫通用版（步數當參數） | 先寫 1、2、3，再提通用版 |

</details>

<details>
<summary>規律與做法</summary>

**遞推式**：f(n) = f(n-1) + f(n-2) + f(n-3)

終止條件最容易寫錯。2.1 用「f(1) = 1、f(2) = 2」當起點，這題如果照抄，算 f(3) 時會用到 f(0)。比較不會錯的想法是：

- **剛好走到第 0 階（也就是已經到頂了）算 1 種**：什麼都不走，這本身就是一種走法。
- **走過頭（n < 0）算 0 種**：這條路不存在。

這樣一來，遞迴不用特別處理 n = 1、2、3，所有情況都用同一條公式，**步數再怎麼變都不用改終止條件**。

迴圈版也一樣：`ways[0] = 1`，然後每一階把「可以跨上來的那幾階」加總。

**解法二：迴圈，每一階加總「從哪幾階可以跨上來」**（改進版，也是通用版）

把 `(1, 2, 3)` 換成任何步數組合都能用，這就是追問 1 的答案。

**解法三：只留最後三個數字**

`a, b, c` 一開始是 f(0)、f(1)、f(2)，每一圈往前推一格。n = 1、2 時答案剛好等於 n，所以可以直接回傳。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | O(3^n)（每層分三支） | O(n) |
| 解法二：迴圈存 list | O(n × k)，k 是步數有幾種（這題 k = 3，就是 O(n)） | O(n) |
| 解法三：三個變數 | O(n) | O(1) |

**一句話怎麼講**：「遞迴每層分三支，是 O(3 的 n 次方)；迴圈每一階看三個前面的值，是 O(n)；只留最後三個數字的話空間是 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：照抄 2.1 的終止條件**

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：如果可以走的步數是參數，例如 `steps = [1, 3, 5]`？**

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

`steps = [1, 2]` 就是 2.1 的答案。時間是 O(n × 步數種類)。

**追問 2：n = 30 時遞迴版要多久？**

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

---

## 2.3 爬樓梯變化：每階有成本，求最小成本【加分】

<!-- solution: ch02_03_min_cost_stairs -->

> 練習：[`practice/ch02_03_min_cost_stairs.py`](practice/ch02_03_min_cost_stairs.py) · 自我檢查：`python3 scripts/check.py ch02_03`

### 題目

`cost[i]` 是踩上第 i 階要付的錢。可以從第 0 階或第 1 階開始，每次走 1 或 2 階，要走到**頂端**（最後一階再往上一步）。最少要付多少錢？（LeetCode 746）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `cost = [10, 15, 20]` | `15` | 從第 1 階開始，付 15，跨 2 階到頂端 |
| `cost = [1, 100, 1, 1, 1, 100, 1, 1, 100, 1]` | `6` | 避開所有 100 |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 頂端是最後一階，還是最後一階再上去？ | 差一格，答案就不同 | 最後一階再上去（位置 n） |
| 起點可以選第 0 或第 1 階嗎？起點要付錢嗎？ | LeetCode 的版本是可以選、踩上去就要付 | 可以選，踩上去才付 |
| 成本會有負數嗎？ | 有負數時「最小」的意義會變 | 都 >= 0 |

</details>

<details>
<summary>規律與做法</summary>

跟爬樓梯一樣想最後一步，只是把「加總走法數」換成「取比較便宜的那條」：

- `best[i]` = 站到位置 i（還沒付 i 的錢）的最小花費。
- 起點可以選，所以 `best[0] = best[1] = 0`。
- 要站到位置 i，只可能從 i-1（付 `cost[i-1]`）或 i-2（付 `cost[i-2]`）上來：`best[i] = min(best[i-1] + cost[i-1], best[i-2] + cost[i-2])`。
- 答案是 `best[n]`，n 是頂端。

</details>

<details>
<summary>複雜度</summary>

時間 O(n)，list 版空間 O(n)、兩個變數版 O(1)。

**一句話怎麼講**：「每個位置只看前兩個位置，時間 O(n)；只留兩個數字的話空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問：如果要知道走了哪幾階？**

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

---

## 2.4 費氏數列【必考】

<!-- solution: ch02_04_fibonacci -->

> 練習：[`practice/ch02_04_fibonacci.py`](practice/ch02_04_fibonacci.py) · 自我檢查：`python3 scripts/check.py ch02_04`

### 題目

回傳第 n 個費氏數：F(0) = 0、F(1) = 1，之後每一項是前兩項的和。

| 輸入 | 輸出 |
|---|---|
| `n = 0` | `0` |
| `n = 1` | `1` |
| `n = 6` | `8` |
| `n = 10` | `55` |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 從 F(0) = 0 開始，還是 F(1) = 1、F(2) = 1 開始？ | 有些題目從 1 開始編號，整個數列會差一格 | F(0) = 0、F(1) = 1 |
| 回傳第 n 個，還是印出前 n 個？ | 輸出格式不同 | 回傳第 n 個 |
| n 最大多少？ | 決定能不能用遞迴 | n 可能很大，用迴圈 |

</details>

<details>
<summary>規律與做法</summary>

題目已經給了遞推式 F(n) = F(n-1) + F(n-2)，終止條件是 F(0) = 0、F(1) = 1。

- 照定義寫遞迴：最直覺，但跟爬樓梯一樣會重複計算。
- 從小算到大：只需要前兩項，所以用兩個變數 `a`、`b`，每一圈往前推一格。

這題和爬樓梯是同一個數列：爬樓梯是 1、2、3、5、8，費氏是 0、1、1、2、3、5、8，**爬樓梯的 f(n) = F(n+1)**。

**解法二：迴圈，只留最後兩個數字**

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

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 遞迴 | O(2^n) | O(n) |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「照定義遞迴會重複算，是指數時間；改成迴圈只留前兩項，時間 O(n)、空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：遞迴版可以不改成迴圈，但變快嗎？**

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

時間變 O(n)，但遞迴深度一樣是 n，n 太大還是會超過遞迴深度上限。面試時先問能不能用內建工具；不行就自己用 dict 存（見 2.1 解法二）。

**追問 2：印出前 n 個費氏數？**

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

---

## 2.5 階乘【必考】

<!-- solution: ch02_05_factorial -->

> 練習：[`practice/ch02_05_factorial.py`](practice/ch02_05_factorial.py) · 自我檢查：`python3 scripts/check.py ch02_05`

### 題目

回傳 n! = 1 × 2 × … × n，規定 0! = 1。

| 輸入 | 輸出 |
|---|---|
| `n = 4` | `24` |
| `n = 1` | `1` |
| `n = 0` | `1` |

### 解法

**寫法一：遞迴**

```python
def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)
```

**寫法二：迴圈**

```python
def factorial_loop(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 0! 要回傳多少？ | 很多人寫成 0 | 0! = 1（數學定義） |
| 會給負數嗎？ | 負數沒有階乘，要決定回傳什麼或丟錯誤 | n >= 0 |
| n 最大多少？ | 遞迴版深度是 n | 不大；很大時用迴圈 |

</details>

<details>
<summary>規律與做法</summary>

- **遞迴**：n! = n × (n-1)!，終止條件是 n <= 1 時回傳 1（同時處理了 0 和 1）。
- **迴圈**：`result` 從 1 開始，乘上 2、3、…、n。

這題的遞迴**不會重複計算**：每一層只呼叫自己一次，是一條直線，不是樹。所以遞迴版和迴圈版時間一樣是 O(n)，差在遞迴要 O(n) 的呼叫堆疊空間。

**寫法一：遞迴**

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

`range(2, n + 1)`：乘 1 沒有意義，所以從 2 開始；n = 0 或 1 時迴圈一次都不跑，直接回傳 1。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 遞迴 | O(n) | O(n)（呼叫堆疊） |
| 迴圈 | O(n) | O(1) |

**一句話怎麼講**：「乘 n 次，時間 O(n)；遞迴版要 n 層呼叫堆疊，所以空間 O(n)，迴圈版是 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：n 很大時遞迴版會怎樣？**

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

**追問 2：負數要怎麼處理？**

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

---

## 2.6 次方【必考】

<!-- solution: ch02_06_power -->

> 練習：[`practice/ch02_06_power.py`](practice/ch02_06_power.py) · 自我檢查：`python3 scripts/check.py ch02_06`

### 題目

不用 `**` 和 `pow()`，回傳 `base` 的 `exp` 次方。

| 輸入 | 輸出 |
|---|---|
| `base = 2, exp = 10` | `1024` |
| `base = 3, exp = 0` | `1` |
| `base = -2, exp = 3` | `-8` |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以用 `**` 嗎？ | 可以的話一行就好，題目就沒意義了，通常是不行 | 不行 |
| `exp` 會是負數嗎？小數呢？ | 負次方要變成倒數，回傳 float | `exp` 是 >= 0 的整數 |
| `exp` 會很大嗎？ | 很大時要用快速冪 | 可能很大 |

</details>

<details>
<summary>規律與做法</summary>

- **迴圈**：`result` 從 1 開始，乘 `exp` 次 `base`。
- **快速冪**：先算一半 `half = base^(exp // 2)`，偶數回傳 `half * half`，奇數再多乘一個 `base`。終止條件是 `exp == 0` 回傳 1。

關鍵是 `half` 只算一次、存起來用兩次。如果寫成「呼叫兩次自己再相乘」，就退回 O(n) 了（見常見錯誤 1）。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 迴圈 | O(exp) | O(1) |
| 快速冪 | O(log exp)（每次減半） | O(log exp)（遞迴深度） |

**一句話怎麼講**：「迴圈要乘 exp 次，是 O(n)；快速冪每次把次方砍一半，只要 log n 層，是 O(log n)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：`exp` 是負數怎麼辦？**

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

**追問 2：快速冪可以不用遞迴嗎？**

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

---

## 2.7 數字各位數加總【必考】

<!-- solution: ch02_07_digit_sum -->

> 練習：[`practice/ch02_07_digit_sum.py`](practice/ch02_07_digit_sum.py) · 自我檢查：`python3 scripts/check.py ch02_07`

### 題目

回傳整數 n 每一位數字的和，負數忽略負號。

| 輸入 | 輸出 |
|---|---|
| `n = 1234` | `10` |
| `n = 0` | `0` |
| `n = -507` | `12` |

### 解法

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

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 可以轉成字串嗎？ | 轉字串最簡單，面試官常要你用數學做 | 兩種都寫 |
| 會給負數嗎？ | 負數用 `%`、`//` 會出現意外的結果（見常見錯誤 1） | 會，忽略負號 |
| 輸入是 int 還是字串？ | 字串的話直接走訪每個字元 | int |

</details>

<details>
<summary>規律與做法</summary>

- `n % 10` 拿到個位數，`n // 10` 去掉個位數。
- 重複到 `n` 變成 0。
- 負數先用 `abs()` 轉正。
- 遞迴版：一個數的各位數和 = 個位數 + 「去掉個位數之後」的各位數和；終止條件是只剩一位數（`n < 10`）。

</details>

<details>
<summary>複雜度</summary>

時間 O(位數) = O(log n)（以 10 為底），因為每一圈 n 除以 10；迴圈版空間 O(1)，遞迴版 O(位數)。

**一句話怎麼講**：「每一圈去掉一位數，跑的次數是位數，也就是 O(log n)；空間 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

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

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：一直加到剩一位數為止？**（例如 38 → 3 + 8 = 11 → 1 + 1 = 2）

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

**追問 2：反過來，把各位數倒過來排（1234 → 4321）？**

同樣用 `% 10` 拿個位數，但不是加起來，而是「答案乘 10 再加上個位數」，見[第 3 章的反轉整數](03-numbers.md)。

</details>

---

## 2.8 打家劫舍【常考】

<!-- solution: ch02_08_house_robber -->

> 練習：[`practice/ch02_08_house_robber.py`](practice/ch02_08_house_robber.py) · 自我檢查：`python3 scripts/check.py ch02_08`

### 題目

一排房子，`nums[i]` 是第 i 間裡的錢。相鄰的兩間不能都偷（會觸發警報），一個晚上最多能偷到多少錢？（LeetCode 198）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[1, 2, 3, 1]` | `4` | 偷第 0、2 間：1 + 3 |
| `[2, 7, 9, 3, 1]` | `12` | 偷第 0、2、4 間：2 + 9 + 1 |
| `[2, 1, 1, 2]` | `4` | 偷頭尾：2 + 2，中間連跳兩間 |
| `[]` | `0` | |

### 解法

**解法一：遞迴**（最直覺，照遞推式寫）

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

**解法二：記憶化**（算過的存起來）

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

**解法三：迴圈存 list**（從小算到大）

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

**解法四：只用兩個變數**（面試的最終版）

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

<details>
<summary>容易看錯的地方</summary>

- 不是「隔一間偷一間」：`[2, 1, 1, 2]` 最好的是偷頭尾，中間連跳兩間（見錯誤 1）。
- 要回傳的是最多能偷**多少錢**，不是偷了哪幾間（要哪幾間見追問 2）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 空的 list 回傳什麼？ | 沒有房子可以偷 | 0 |
| 錢會有負數嗎？ | 有負數的話寧可不偷，要確認寫法還成立 | 都 >= 0 |
| 房子排成一列，還是圍成一圈（頭尾也相鄰）？ | 圍成一圈是 LeetCode 213，要拆成兩次算（見追問 1） | 排成一列 |

</details>

<details>
<summary>規律與做法</summary>

**遞推式**：best(k) = max(best(k-1), best(k-2) + nums[k-1])

- **白話**：best(k) 是「只看前 k 間」最多能偷多少。想最後一間（第 k 間）偷不偷：
  - 不偷：跟只看前 k-1 間一樣，是 best(k-1)。
  - 偷：前一間就不能偷，所以是前 k-2 間的最好結果，再加上這一間的錢 nums[k-1]。
- **終止條件**：best(0) = 0（沒有房子）、best(1) = nums[0]（只有一間就偷它）。

跟 [2.1 爬樓梯](#21-爬樓梯必考) 是同一個套路：只用到前兩項，所以寫法可以從遞迴一路改到兩個變數。差別只在爬樓梯是把兩種來源**加起來**，這題是兩種選擇取**比較大**的。

**解法一：遞迴**（最直覺，照遞推式寫）

- 裡面的 `best(k)` 是函式裡的函式，可以直接讀外面的 `nums`。
- 每一層分兩支，同一個 best(k) 會被算很多次，跟爬樓梯的純遞迴一樣是指數時間。

**解法二：記憶化**（算過的存起來）

- `memo` 開在外層函式裡，每次呼叫 `rob_memo` 都是新的 dict，不會拿到上一題的答案。

**解法三：迴圈存 list**（從小算到大）

- `dp` 開 n + 1 格，`dp[k]` 對應「前 k 間」，`dp[0] = 0` 就是沒有房子。
- 空的 list 要先擋掉，不然 `dp[1] = nums[0]` 會出錯（見錯誤 3）。

**解法四：只用兩個變數**（面試的最終版）

- `a` 是 best(k-2)、`b` 是 best(k-1)，一開始都是 0，等於「前面還沒有房子」。
- `a, b = b, max(b, a + x)` 是同時更新，右邊用的都是舊的值。
- 空的 list 迴圈一次都不跑，直接回傳 0，不用另外處理。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | O(2^n)（每層分兩支） | O(n)（遞迴深度） |
| 解法二：記憶化 | O(n) | O(n) |
| 解法三：迴圈存 list | O(n) | O(n) |
| 解法四：兩個變數 | O(n) | O(1) |

**一句話怎麼講**：「每間房子只看一次、只跟前兩個答案比，時間 O(n)；因為只需要前兩項，用兩個變數空間是 O(1)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：以為是隔一間偷一間**

```python
def rob_alternate(nums):
    return max(sum(nums[0::2]), sum(nums[1::2]))

print(rob_alternate([2, 1, 1, 2]), rob_two_vars([2, 1, 1, 2]))
```

<!-- output -->
```text
3 4
```
<!-- /output -->

偶數位是 2 + 1、奇數位是 1 + 2，都是 3。最好的是偷頭尾 2 + 2 = 4，中間連跳兩間；「隔一間偷一間」只是其中兩種選法。

**錯誤 2：兩個變數分兩行更新**

```python
def rob_two_lines(nums):
    a, b = 0, 0
    for x in nums:
        a = b
        b = max(b, a + x)
    return b

print(rob_two_lines([2, 7, 9, 3, 1]), rob_two_vars([2, 7, 9, 3, 1]))
```

<!-- output -->
```text
22 12
```
<!-- /output -->

`a = b` 先執行，下一行的 `a + x` 用到的已經是新的 `a`（也就是 best(k-1)），等於前一間也偷了，結果變成全部加起來：2 + 7 + 9 + 3 + 1 = 22。

**錯誤 3：list 版沒擋空的 list**

<!-- verify: error IndexError -->

```python
def rob_list_no_check(nums):
    n = len(nums)
    dp = [0] * (n + 1)
    dp[1] = nums[0]
    for k in range(2, n + 1):
        dp[k] = max(dp[k - 1], dp[k - 2] + nums[k - 1])
    return dp[n]

print(rob_list_no_check([2, 7, 9, 3, 1]))
print(rob_list_no_check([]))
```

<!-- output -->
```text
12
IndexError: list index out of range
```
<!-- /output -->

空的 list 沒有 `nums[0]`，`dp[1] = nums[0]` 這一行在讀 `nums[0]` 時就出錯了。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：房子圍成一圈，第一間和最後一間也相鄰？**（LeetCode 213）

頭尾不能同時偷，就拆成兩種情況：不偷最後一間（`nums[:-1]`）、不偷第一間（`nums[1:]`），各算一次取大的。只有一間時要先擋掉，不然兩種情況都是空的：

```python
def rob_circle(nums):
    if len(nums) == 1:
        return nums[0]
    return max(rob_two_vars(nums[:-1]), rob_two_vars(nums[1:]))

print(rob_circle([2, 3, 2]), rob_circle([1, 2, 3, 1]), rob_circle([5]))
```

<!-- output -->
```text
3 4 5
```
<!-- /output -->

**追問 2：要知道偷了哪幾間？**

用 list 版，從 `dp[n]` 倒著找：`dp[k] == dp[k - 1]` 代表第 k 間沒偷，往前一間；不然就是偷了，記下它再往前跳兩間。

```python
def rob_houses(nums):
    n = len(nums)
    dp = [0] * (n + 1)
    if n > 0:
        dp[1] = nums[0]
    for k in range(2, n + 1):
        dp[k] = max(dp[k - 1], dp[k - 2] + nums[k - 1])
    picked = []
    k = n
    while k >= 1:
        if dp[k] == dp[k - 1]:
            k -= 1
        else:
            picked.append(k - 1)
            k -= 2
    return dp[n], picked[::-1]

print(rob_houses([2, 7, 9, 3, 1]), rob_houses([2, 1, 1, 2]))
```

<!-- output -->
```text
(12, [0, 2, 4]) (4, [0, 3])
```
<!-- /output -->

</details>

---

## 2.9 零錢兌換【常考】

<!-- solution: ch02_09_coin_change -->

> 練習：[`practice/ch02_09_coin_change.py`](practice/ch02_09_coin_change.py) · 自我檢查：`python3 scripts/check.py ch02_09`

### 題目

`coins` 是硬幣的面額，每種都有無限多個。湊出 `amount` 最少要幾個硬幣？湊不出來回傳 -1。（LeetCode 322）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `coins = [1, 2, 5], amount = 11` | `3` | 5 + 5 + 1 |
| `coins = [1, 3, 4], amount = 6` | `2` | 3 + 3 |
| `coins = [2], amount = 3` | `-1` | 湊不出來 |
| `coins = [1], amount = 0` | `0` | 不用任何硬幣 |

### 解法

**解法一：遞迴**（最直覺，會重複計算）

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

**解法二：記憶化**（算過的存起來）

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

**解法三：迴圈**（面試的主解）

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

<details>
<summary>容易看錯的地方</summary>

- 要的是**最少幾個硬幣**，不是「有幾種湊法」（有幾種湊法見追問 1）。
- 每種面額可以用無限多次。
- 湊不出來要回傳 -1，不是 0，也不是無限大。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 每種硬幣可以用幾次？ | 只能用一次就是另一題（0/1 背包） | 無限次 |
| 湊不出來回傳什麼？ | 決定最後怎麼轉換 | -1 |
| amount 會是 0 嗎？ | 不用任何硬幣就湊好了 | 回傳 0 |
| 面額會有 0 或負數嗎？ | 0 元硬幣會讓遞迴停不下來 | 都是正整數 |

</details>

<details>
<summary>規律與做法</summary>

**遞推式**：fewest(a) = 1 + min(fewest(a - c))，對每個 c <= a 的面額取最小；fewest(0) = 0

- **白話**：湊出 a 的最後一枚硬幣一定是某個面額 c，拿掉它之後，剩下的 a - c 也要用最少的硬幣湊出來。每種 c 都試一次，取最少的，再加上最後那一枚。
- **跟爬樓梯的差別**：爬樓梯是把每種最後一步的走法數**加起來**，這題是在每種最後一枚裡取**最少**的。
- **湊不出來怎麼表示**：用 `float("inf")`。它比任何整數都大，`min` 的時候會被真正湊得出來的答案取代，而且 `inf + 1` 還是 `inf`；最後再換成題目要的 -1。也可以用 `amount + 1` 代替：面額最小是 1，任何湊法最多用 amount 個，所以 amount + 1 一定比真正的答案大，好處是全程都是整數。

**解法一：遞迴**（最直覺，會重複計算）

- fewest(11) 會去算 fewest(10)、fewest(9)、fewest(6)，fewest(10) 又會再算一次 fewest(9)……同一個金額被算很多次。

**解法二：記憶化**（算過的存起來）

- `memo[a]` 存 fewest(a)，連「湊不出來」的無限大也存，下次遇到同一個金額直接查。

**解法三：迴圈**（面試的主解）

- `dp[a]` 是湊出 a 最少幾個硬幣。`dp[0] = 0`，其他先設成無限大（還不知道湊不湊得出來）。
- a 從 1 算到 amount，`dp[a - c]` 一定已經算好了，因為 a - c 比 a 小。

`coins = [1, 3, 4]`、`amount = 6` 時，dp 從 0 算到 6：

```python
coins, amount = [1, 3, 4], 6
dp = [0] + [float("inf")] * amount
for a in range(1, amount + 1):
    for c in coins:
        if c <= a:
            dp[a] = min(dp[a], dp[a - c] + 1)
print(dp)
```

<!-- output -->
```text
[0, 1, 2, 1, 1, 2, 2]
```
<!-- /output -->

</details>

<details>
<summary>複雜度</summary>

k 是面額的種類數：

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | 指數級（每層分 k 支） | O(amount)（遞迴深度） |
| 解法二：記憶化 | O(amount × k) | O(amount) |
| 解法三：迴圈 | O(amount × k) | O(amount) |

**一句話怎麼講**：「從 1 到 amount 每個金額都試一遍每種面額，時間 O(amount × k)；dp 陣列長度 amount + 1，空間 O(amount)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：先拿最大的（貪心）**

```python
def coin_change_greedy(coins, amount):
    count = 0
    for c in sorted(coins, reverse=True):
        count += amount // c
        amount %= c
    return count if amount == 0 else -1

print(coin_change_greedy([1, 3, 4], 6), coin_change([1, 3, 4], 6))
print(coin_change_greedy([2, 5], 6), coin_change([2, 5], 6))
```

<!-- output -->
```text
3 2
-1 3
```
<!-- /output -->

湊 6 元時先拿 4，剩下 2 只能用兩個 1，共 3 個；其實 3 + 3 只要 2 個。`[2, 5]` 湊 6 更糟：先拿 5 剩 1 就湊不出來了，但 2 + 2 + 2 可以。貪心只在某些面額組合下剛好是對的，題目給的面額不一定是。

**錯誤 2：dp 的初始值用 0**

```python
def coin_change_zero_init(coins, amount):
    dp = [0] * (amount + 1)
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount]

print(coin_change_zero_init([1, 2, 5], 11), coin_change([1, 2, 5], 11))
```

<!-- output -->
```text
0 3
```
<!-- /output -->

求最小值時，起點是 0 的話 `min` 永遠不會比 0 大，每一格都停在 0。求最小值的起點要用「不可能」的大值。

**錯誤 3：最後忘了把無限大換成 -1**

```python
def coin_change_no_convert(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount]

print(coin_change_no_convert([2], 3), coin_change_no_convert([1, 2, 5], 11))
```

<!-- output -->
```text
inf 3
```
<!-- /output -->

湊得出來時答案正確，湊不出來時回傳的是 `inf`，不是題目要的 -1。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：改問有幾種湊法？**（LeetCode 518）

`min` 換成加總、初始值 `ways[0] = 1`（什麼都不放也是一種）。要注意兩層迴圈的順序：

```python
def coin_combinations(coins, amount):
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


def coin_orderings(coins, amount):
    ways = [1] + [0] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                ways[a] += ways[a - c]
    return ways[amount]

print(coin_combinations([1, 2, 5], 5), coin_orderings([1, 2, 5], 5))
```

<!-- output -->
```text
4 9
```
<!-- /output -->

外層跑面額時，每種組合只會照面額的順序數一次：5、2+2+1、2+1+1+1、1+1+1+1+1，共 4 種。外層跑金額時，1+2+2 和 2+1+2 會被當成不同，數的是排列。[2.1 爬樓梯](#21-爬樓梯必考) 就是後者：1+2 和 2+1 算兩種走法。

**追問 2：amount 很大時記憶化版會怎樣？**

<!-- verify: error RecursionError -->

```python
print(coin_change([1], 5000))
print(coin_change_memo([1], 5000))
```

<!-- output -->
```text
5000
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

只有 1 元硬幣時，記憶化版要從 fewest(5000) 一路遞迴到 fewest(0)，深度 5000，超過 Python 的遞迴深度上限；迴圈版沒有這個問題。

</details>

---

## 2.10 走格子【常考】

<!-- solution: ch02_10_unique_paths -->

> 練習：[`practice/ch02_10_unique_paths.py`](practice/ch02_10_unique_paths.py) · 自我檢查：`python3 scripts/check.py ch02_10`

### 題目

m 列、n 欄的格子，從左上角走到右下角，每一步只能**往右**或**往下**，總共有幾種不同的走法？（LeetCode 62）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `m = 3, n = 7` | `28` | |
| `m = 3, n = 2` | `3` | 右下下、下右下、下下右 |
| `m = 3, n = 3` | `6` | |
| `m = 1, n = 1` | `1` | 起點就是終點 |

### 解法

**解法一：遞迴**（最直覺，照遞推式寫）

```python
def unique_paths_recursive(m, n):
    if m == 1 or n == 1:
        return 1
    return unique_paths_recursive(m - 1, n) + unique_paths_recursive(m, n - 1)
```

**解法二：記憶化**（算過的存起來）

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

**解法三：二維表格**（從左上算到右下）

```python
def unique_paths_table(m, n):
    grid = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(1, n):
            grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
    return grid[m - 1][n - 1]
```

**解法四：只留一列**（面試的最終版）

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

<details>
<summary>容易看錯的地方</summary>

- m 是列數（往下的方向）、n 是欄數（往右的方向）。這題 m、n 對調答案一樣，但寫表格時 `grid[r][c]` 的 r、c 不能搞混。
- 起點和終點都算格子：1 × 1 的答案是 1，不是 0。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| m、n 最小是多少？ | 決定終止條件 | 都 >= 1 |
| 只能往右、往下嗎？ | 可以往上、往左就會繞圈，是另一題 | 只能往右、往下 |
| 格子裡有障礙物嗎？ | 有的話每一格要多判斷（見追問 2） | 沒有 |

</details>

<details>
<summary>規律與做法</summary>

**遞推式**：paths(m, n) = paths(m - 1, n) + paths(m, n - 1)

- **白話**：走到右下角的最後一步，只可能從上面那格下來，或從左邊那格過來。所以走法數 = 走到上面那格的走法 + 走到左邊那格的走法。
- **終止條件**：只有一列（m = 1）或只有一欄（n = 1）時，只能一路直走，1 種。
- 跟 [2.1 爬樓梯](#21-爬樓梯必考) 一樣是「最後一步有兩種來源，加起來」，只是從一維變成二維。

**解法一：遞迴**（最直覺，照遞推式寫）

3 × 3 的呼叫樹，同一個大小的格子被算了好幾次：

<!-- gen: calls(unique_paths_recursive(3, 3)) -->

```text
unique_paths_recursive(3, 3) → 6
├── unique_paths_recursive(2, 3) → 3
│   ├── unique_paths_recursive(1, 3) → 1
│   └── unique_paths_recursive(2, 2) → 2
│       ├── unique_paths_recursive(1, 2) → 1
│       └── unique_paths_recursive(2, 1) → 1
└── unique_paths_recursive(3, 2) → 3
    ├── unique_paths_recursive(2, 2) → 2   ← 重複
    │   ├── unique_paths_recursive(1, 2) → 1   ← 重複
    │   └── unique_paths_recursive(2, 1) → 1   ← 重複
    └── unique_paths_recursive(3, 1) → 1

共呼叫 11 次，其中 3 次的參數之前已經算過
```

<!-- /gen -->

**解法二：記憶化**（算過的存起來）

- key 是 `(m, n)` 這個 tuple，兩個數字一起才代表一個子問題。
- `memo=None` 再在函式裡建新的 dict，原因跟 2.1 的 `climb_memo` 一樣。

**解法三：二維表格**（從左上算到右下）

- `grid[r][c]` 是走到第 r 列第 c 欄的走法數。第一列和第一欄都只有 1 種，所以整張表先填 1，再從 `grid[1][1]` 開始填。
- 每一格 = 上面一格 + 左邊一格。3 × 4 的表：

```python
m, n = 3, 4
grid = [[1] * n for _ in range(m)]
for r in range(1, m):
    for c in range(1, n):
        grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
for row in grid:
    print(row)
```

<!-- output -->
```text
[1, 1, 1, 1]
[1, 2, 3, 4]
[1, 3, 6, 10]
```
<!-- /output -->

**解法四：只留一列**（面試的最終版）

- 算第 r 列時只需要第 r - 1 列，所以只留一列。
- 更新 `row[c]` 之前，它還是上一列的值（上面那格）；`row[c - 1]` 已經更新成這一列（左邊那格），所以 `row[c] += row[c - 1]` 就是「上面 + 左邊」。

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：遞迴 | 指數級（每層分兩支） | O(m + n)（遞迴深度） |
| 解法二：記憶化 | O(m × n) | O(m × n) |
| 解法三：二維表格 | O(m × n) | O(m × n) |
| 解法四：只留一列 | O(m × n) | O(n) |

**一句話怎麼講**：「每一格只算一次，時間 O(m × n)；算下一列只需要上一列，所以空間可以降到 O(n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：終止條件只寫 `m == 1`**

<!-- verify: error RecursionError -->

```python
def unique_paths_one_base(m, n):
    if m == 1:
        return 1
    return unique_paths_one_base(m - 1, n) + unique_paths_one_base(m, n - 1)

print(unique_paths_one_base(3, 2))
```

<!-- output -->
```text
RecursionError: maximum recursion depth exceeded
```
<!-- /output -->

n 那一支沒有終止條件，會一直減成 0、-1、-2……永遠停不下來。只有一欄時也只有 1 種走法，`n == 1` 也要寫。

**錯誤 2：表格的內層迴圈從 0 開始**

```python
def unique_paths_from_zero(m, n):
    grid = [[1] * n for _ in range(m)]
    for r in range(1, m):
        for c in range(n):
            grid[r][c] = grid[r - 1][c] + grid[r][c - 1]
    return grid[m - 1][n - 1]

print(unique_paths_from_zero(3, 3), unique_paths_table(3, 3))
```

<!-- output -->
```text
10 6
```
<!-- /output -->

c = 0 時 `grid[r][c - 1]` 是 `grid[r][-1]`，拿到的是同一列的最後一格。不會報錯，但第一欄被改成不是 1，後面全錯。第一欄本來就只有 1 種走法，內層要從 c = 1 開始。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：可以直接用公式算嗎？**

可以。不管怎麼走，總共都要往下 m - 1 步、往右 n - 1 步，共 m + n - 2 步；不同的走法就是「哪幾步是往下」，所以答案是組合數 C(m + n - 2, m - 1)：

```python
import math

def unique_paths_comb(m, n):
    return math.comb(m + n - 2, m - 1)

print(unique_paths_comb(3, 7), unique_paths_comb(3, 3), unique_paths_comb(23, 12))
```

<!-- output -->
```text
28 6 193536720
```
<!-- /output -->

面試時先講 DP，再補「其實有公式」，兩個都會最好。

**追問 2：格子裡有障礙物？**（LeetCode 63）

`grid` 裡 1 是障礙物、0 是空地。障礙物那格是 0 種走法；第一列、第一欄不能再直接填 1，因為障礙物後面就過不去了，所以每一格都照「上面 + 左邊」算，超出邊界的當 0：

```python
def unique_paths_obstacles(grid):
    m, n = len(grid), len(grid[0])
    ways = [[0] * n for _ in range(m)]
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 1:
                ways[r][c] = 0
            elif r == 0 and c == 0:
                ways[r][c] = 1
            else:
                up = ways[r - 1][c] if r > 0 else 0
                left = ways[r][c - 1] if c > 0 else 0
                ways[r][c] = up + left
    return ways[m - 1][n - 1]

print(unique_paths_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]))
print(unique_paths_obstacles([[0, 1, 0], [0, 0, 0]]))
```

<!-- output -->
```text
2
1
```
<!-- /output -->

</details>

---

## 2.11 最長遞增子序列【加分】

<!-- solution: ch02_11_longest_increasing_subsequence -->

> 練習：[`practice/ch02_11_longest_increasing_subsequence.py`](practice/ch02_11_longest_increasing_subsequence.py) · 自我檢查：`python3 scripts/check.py ch02_11`

### 題目

回傳 `nums` 裡最長的**嚴格遞增子序列**有多長。子序列可以跳著選，但要維持原本的先後順序。（LeetCode 300）

| 輸入 | 輸出 | 說明 |
|---|---|---|
| `[10, 9, 2, 5, 3, 7, 101, 18]` | `4` | 例如 2, 3, 7, 18 |
| `[0, 1, 0, 3, 2, 3]` | `4` | 0, 1, 2, 3 |
| `[7, 7, 7, 7]` | `1` | 相等不算遞增 |
| `[]` | `0` | |

### 解法

**解法一：DP，O(n²)**（面試的主解）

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

**解法二：二分搜尋，O(n log n)**（加分）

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

<details>
<summary>容易看錯的地方</summary>

- **子序列**可以跳著選（2, 5, 7, 101 跳過了 3）；**子陣列**才要連續。看成子陣列就變成另一題（見錯誤 2）。
- 嚴格遞增：相等不算，`[7, 7, 7, 7]` 的答案是 1。
- 回傳的是長度，不是子序列本身（要序列見追問 1）。

</details>

<details>
<summary>該反問的邊界</summary>

| 問什麼 | 為什麼要問 | 沒得問時的假設 |
|---|---|---|
| 嚴格遞增，還是可以相等？ | `<` 和 `<=` 只差一個字，答案不同（見錯誤 3） | 嚴格遞增 |
| 要長度，還是子序列本身？ | 要序列的話要多記每個數接在誰後面 | 長度 |
| 空的 list 回傳什麼？ | `max([])` 會出錯，要先擋 | 0 |

</details>

<details>
<summary>規律與做法</summary>

**遞推式**：dp[i] = 1 + max(dp[j])，j < i 而且 nums[j] < nums[i]；找不到這樣的 j 時 dp[i] = 1

- **白話**：dp[i] 是「以 nums[i] 結尾」的最長遞增子序列長度。nums[i] 可以接在前面任何一個比它小的數後面，挑接上去最長的那條。
- **答案是 max(dp)**，不是 dp[-1]：最長的那條不一定以最後一個數結尾（見錯誤 1）。
- 跟前面幾題的差別：前面只看前一兩項，這題要往前看全部，所以是兩層迴圈 O(n²)。

**解法一：DP，O(n²)**（面試的主解）

`[10, 9, 2, 5, 3, 7, 101, 18]` 每個位置的 dp：

```python
nums = [10, 9, 2, 5, 3, 7, 101, 18]
dp = [1] * len(nums)
for i in range(len(nums)):
    for j in range(i):
        if nums[j] < nums[i]:
            dp[i] = max(dp[i], dp[j] + 1)
print(nums)
print(dp)
```

<!-- output -->
```text
[10, 9, 2, 5, 3, 7, 101, 18]
[1, 1, 1, 2, 2, 3, 4, 4]
```
<!-- /output -->

**解法二：二分搜尋，O(n log n)**（加分）

- `tails[k]` 是「長度 k + 1 的遞增子序列裡，最小的結尾」。結尾越小，後面越容易再接上去。
- 每來一個 x：比 `tails` 裡全部都大，就接在最後面（最長的長度多 1）；不然用 `bisect_left` 找到第一個 >= x 的位置，換成 x（同樣長度，結尾變小）。
- `tails` 一定是遞增的，所以可以用二分搜尋。`bisect_left` 找的是「第一個 >= x」，相等的數會被換掉、不會接上去，所以是嚴格遞增。

同一個例子，每一步之後的 `tails`：

```python
from bisect import bisect_left

tails = []
for x in [10, 9, 2, 5, 3, 7, 101, 18]:
    i = bisect_left(tails, x)
    if i == len(tails):
        tails.append(x)
    else:
        tails[i] = x
    print(x, tails)
```

<!-- output -->
```text
10 [10]
9 [9]
2 [2]
5 [2, 5]
3 [2, 3]
7 [2, 3, 7]
101 [2, 3, 7, 101]
18 [2, 3, 7, 18]
```
<!-- /output -->

</details>

<details>
<summary>複雜度</summary>

| 寫法 | 時間 | 空間 |
|---|---|---|
| 解法一：DP | O(n²)（兩層迴圈） | O(n) |
| 解法二：二分搜尋 | O(n log n)（每個數做一次二分搜尋） | O(n) |

**一句話怎麼講**：「每個位置都往前看一遍，時間 O(n²)、空間 O(n)；用 tails 加二分搜尋可以降到 O(n log n)。」

</details>

<details>
<summary>常見錯誤</summary>

**錯誤 1：回傳 `dp[-1]`**

```python
def lis_last(nums):
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return dp[-1]

print(lis_last([1, 3, 6, 7, 2]), lis_dp([1, 3, 6, 7, 2]))
```

<!-- output -->
```text
2 4
```
<!-- /output -->

`dp[-1]` 是「以最後一個數 2 結尾」的長度。最長的 1, 3, 6, 7 是以 7 結尾，要取整個 dp 的最大值。

**錯誤 2：當成連續的子陣列**

```python
def longest_increasing_run(nums):
    best = cur = 1
    for i in range(1, len(nums)):
        cur = cur + 1 if nums[i] > nums[i - 1] else 1
        best = max(best, cur)
    return best

print(longest_increasing_run([10, 9, 2, 5, 3, 7, 101, 18]), lis_dp([10, 9, 2, 5, 3, 7, 101, 18]))
```

<!-- output -->
```text
3 4
```
<!-- /output -->

這是「最長的連續遞增子陣列」，最長只有 3, 7, 101 這一段。子序列可以跳過中間不要的數，例如 2, 5, 7, 101，所以答案是 4。

**錯誤 3：嚴格遞增寫成可以相等**

```python
from bisect import bisect_right

def lis_non_strict(nums):
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] <= nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def lis_bisect_right(nums):
    tails = []
    for x in nums:
        i = bisect_right(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

print(lis_non_strict([7, 7, 7, 7]), lis_bisect_right([7, 7, 7, 7]), lis_dp([7, 7, 7, 7]))
```

<!-- output -->
```text
4 4 1
```
<!-- /output -->

`<=`、`bisect_right` 都會讓相等的數接上去，四個 7 被當成長度 4 的遞增子序列；嚴格遞增的答案是 1。

</details>

<details>
<summary>追問與變化題</summary>

**追問 1：要印出子序列本身？**

多一個 `prev[i]` 記下 nums[i] 接在哪一個位置後面，最後從 dp 最大的位置倒著走回去：

```python
def lis_sequence(nums):
    if not nums:
        return []
    dp = [1] * len(nums)
    prev = [-1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j
    i = dp.index(max(dp))
    seq = []
    while i != -1:
        seq.append(nums[i])
        i = prev[i]
    return seq[::-1]

print(lis_sequence([10, 9, 2, 5, 3, 7, 101, 18]))
```

<!-- output -->
```text
[2, 5, 7, 101]
```
<!-- /output -->

**追問 2：二分搜尋版最後的 `tails` 就是那個子序列嗎？**

不一定。`tails` 的長度是對的，但裡面的數不一定能照原本的順序排出來：

```python
tails = []
for x in [3, 4, 1]:
    i = bisect_left(tails, x)
    if i == len(tails):
        tails.append(x)
    else:
        tails[i] = x
print(tails, lis_bisect([3, 4, 1]))
```

<!-- output -->
```text
[1, 4] 2
```
<!-- /output -->

`[1, 4]` 長度 2 是對的，但原本的 1 在 4 後面，`[1, 4]` 不是 `[3, 4, 1]` 的子序列。真正的答案是 `[3, 4]`。要印出序列的話，用追問 1 的 DP 版比較直接。

</details>
